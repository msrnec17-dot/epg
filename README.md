# EPG vodič: Hrvatska, Srbija, BiH

Svaki dan se automatski povuče vodič s iptv-epg.org za HR, RS i BA i spoji u jednu datoteku.

Link za IPTV aplikaciju (običan XML):

    https://raw.githubusercontent.com/msrnec17-dot/epg/podaci/epg_hr_rs_ba.xml

Isti vodič, stisnut (manji, za aplikacije koje podržavaju .gz):

    https://raw.githubusercontent.com/msrnec17-dot/epg/podaci/epg_hr_rs_ba.xml.gz

Kanali su poredani: prvo hrvatski, pa srpski, pa bosanski.

Ručno osvježavanje: kartica **Actions** > **Osvježi EPG** > **Run workflow**.

## Kanali po kategorijama

Datoteka `kanali_po_kategorijama.csv` razvrstava svih 714 kanala (Hrvatska, Sport, Filmovi, Dokumentarni, Glazba, Crtići, Lokalne TV postaje, Vijesti, Radio, Ostalo, 18+), s logotipom. Razvrstavanje je po nazivu kanala, pa ga se može ručno ispraviti u CSV-u.

    https://raw.githubusercontent.com/msrnec17-dot/epg/main/kanali_po_kategorijama.csv
