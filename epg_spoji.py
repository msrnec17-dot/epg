#!/usr/bin/env python3
"""
Spaja iptv-epg.org vodiče za više država (zadano: HR, RS, BA) u jedan XMLTV file.

Upotreba:
    python3 epg_spoji.py                      # piše u ./izlaz/epg_hr_rs_ba.xml(.gz)
    python3 epg_spoji.py /putanja/do/izlaza   # piše u zadani direktorij
    python3 epg_spoji.py izlaz hr rs ba me    # drugi popis država

Samo standardna Python biblioteka (nema instalacije paketa).
Ako preuzimanje jedne države ne uspije, koristi se zadnja ispravna kopija iz
direktorija "kesa". Postojeći izlaz se ne prepisuje ako nijedna država nije ispravna.
"""
import gzip
import os
import shutil
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET

URL = "https://iptv-epg.org/files/epg-{c}.xml.gz"
ZADANE_DRZAVE = ["hr", "rs", "ba"]


def preuzmi(drzava, kesa):
    cilj = os.path.join(kesa, f"epg-{drzava}.xml.gz")
    tmp = cilj + ".tmp"
    req = urllib.request.Request(URL.format(c=drzava), headers={"User-Agent": "epg-spoji/1.0"})
    with urllib.request.urlopen(req, timeout=180) as r, open(tmp, "wb") as f:
        shutil.copyfileobj(r, f)
    # provjera da je ispravan gzip i XMLTV prije nego prepišemo staru kopiju
    with gzip.open(tmp, "rb") as f:
        root = ET.parse(f).getroot()
    if root.tag != "tv" or not root.findall("channel"):
        raise ValueError("neispravan XMLTV")
    os.replace(tmp, cilj)
    return cilj


def ucitaj(putanja):
    with gzip.open(putanja, "rb") as f:
        return ET.parse(f).getroot()


def main():
    izlaz_dir = sys.argv[1] if len(sys.argv) > 1 else "izlaz"
    drzave = [d.lower() for d in sys.argv[2:]] or ZADANE_DRZAVE
    kesa = os.path.join(izlaz_dir, "kesa")
    os.makedirs(kesa, exist_ok=True)

    koristeno = []
    korijeni = {}
    for d in drzave:
        try:
            p = preuzmi(d, kesa)
            print(f"[{d}] preuzeto")
        except Exception as e:  # noqa: BLE001
            p = os.path.join(kesa, f"epg-{d}.xml.gz")
            if not os.path.exists(p):
                print(f"[{d}] PRESKOČENO: {e}")
                continue
            print(f"[{d}] preuzimanje nije uspjelo ({e}); koristim zadnju kopiju")
        try:
            korijeni[d] = ucitaj(p)
            koristeno.append(d)
        except Exception as e:  # noqa: BLE001
            print(f"[{d}] PRESKOČENO, kopija nije ispravna: {e}")

    if not koristeno:
        print("Nijedna država nije ispravna; postojeći izlaz ostaje nepromijenjen.")
        sys.exit(1)

    kanali = {}      # id -> element
    programi = {}    # (kanal, start) -> element
    sukobi = 0
    for d in koristeno:
        for c in korijeni[d].findall("channel"):
            cid = c.get("id")
            if cid in kanali:
                sukobi += 1
                continue
            kanali[cid] = c
        for p in korijeni[d].findall("programme"):
            kljuc = (p.get("channel"), p.get("start"))
            if p.get("channel") in kanali and kljuc not in programi:
                programi[kljuc] = p

    tv = ET.Element("tv", {
        "generator-info-name": "epg_spoji.py",
        "source-info-name": "iptv-epg.org (" + ",".join(koristeno) + ")",
    })
    redoslijed = {"hr": 0, "rs": 1, "bh": 2}  # prvo hrvatski, pa srpski, pa bosanski kanali
    for cid in sorted(kanali, key=lambda i: (redoslijed.get(i.rsplit(".", 1)[-1], 3),
                                             (kanali[i].findtext("display-name") or i).lower())):
        tv.append(kanali[cid])
    for kljuc in sorted(programi):
        tv.append(programi[kljuc])

    ET.indent(tv)
    ime = "epg_" + "_".join(koristeno)
    xml_put = os.path.join(izlaz_dir, ime + ".xml")
    gz_put = xml_put + ".gz"

    fd, tmp = tempfile.mkstemp(dir=izlaz_dir, suffix=".xml")
    os.close(fd)
    ET.ElementTree(tv).write(tmp, encoding="utf-8", xml_declaration=True)
    os.chmod(tmp, 0o644)
    os.replace(tmp, xml_put)
    with open(xml_put, "rb") as fi, gzip.open(gz_put + ".tmp", "wb", compresslevel=6) as fo:
        shutil.copyfileobj(fi, fo)
    os.replace(gz_put + ".tmp", gz_put)

    print(f"Gotovo: {len(kanali)} kanala, {len(programi)} programa, "
          f"preskočenih duplikata kanala: {sukobi}")
    print(xml_put)
    print(gz_put)


if __name__ == "__main__":
    main()
