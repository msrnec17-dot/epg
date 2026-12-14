import csv, re, sys, collections
src, dst = sys.argv[1], sys.argv[2]
def has(s, *w): return any(x in s for x in w)

def kategorija(i, n):
    s = (i + ' ' + n).lower()
    nm = re.sub(r'^(bh|hr|rs|hrvatski|fit|tv) - ', '', n.lower())
    cc = i.rsplit('.', 1)[-1]
    if has(nm, 'hustler', 'private tv', 'brazzers', 'realty kings', 'reality kings', 'redlight', 'dusk!'):
        return '18+'
    if i.startswith('Radio') or i.startswith('mojRADIO') or nm.startswith('radio '):
        return 'Radio'
    if nm.startswith('hrt'):
        return 'Hrvatska'
    # crtići
    if has(nm, 'cartoon', 'disney', 'nickelodeon', 'nick jr', 'nickjr', 'nicktoons', 'baby tv', 'jim jam', 'jimjam',
           'minimax', 'pikaboo', 'kika', 'super rtl', 'toon kids', 'kockica', 'idjkids', 'idj kids', 'pink kids',
           'super kids', 'mini tv', 'poletarac', 'kazbuka', 'pickbox'):
        return 'Crtići'
    # sport
    if has(nm, 'arena', 'sport klub', 'sportklub', 'eurosport', 'maxsport', 'sport 1', 'sportska', 'nova sport',
           'm4 sport', 'nba tv', 'premier league', 'prva kick', 'trace sport', 'extreme sports', 'motorvision',
           'gp1', 'hajduk', 'fast&fun', 'fast & fun', 'lov i ribolov') or re.fullmatch(r'sk( \d+| esports| fight| golf)?', nm):
        return 'Sport'
    # glazba
    if has(nm, 'mtv', 'cmc', 'bravo music', 'bn music', 'music box', 'folk box', 'pink music', 'pink hits', 'pink koncert',
           'pink folk', 'pink&roll', 'iconcerts', 'klasik', 'stingray', 'toxic', 'trace urban', 'k:cn 2', 'k::cn music',
           'rts muzika', 'klape i tambure', 'balkanika', 'jugoton', 'o kanal music', 'nick music', 'nickmusic',
           'grand', 'dm sat', 'superstar', 'club mtv'):
        return 'Glazba'
    # dokumentarni
    if has(nm, 'discovery', 'national geographic', 'nat geo', 'animal planet', 'bbc earth', 'history', 'viasat explore',
           'viasat nature', 'da vinci', 'doku tv', 'dox tv', 'cgtn documentary', 'crime & investigation',
           'crime and investigation', 'id xtra', 'planet earth', 'rts nauka', 'pink pedia', 'travel channel', 'balkan trip') \
       or nm in ('id',):
        return 'Dokumentarni'
    # filmovi i serije
    if has(nm, 'hbo', 'cinemax', 'cinemania', 'cinestar', 'filmbox', 'star movies', 'star crime', 'star life', 'amc',
           'axn', 'epic drama', 'kino tv', 'cinema tv', 'tv 1000', 'euro cinema', 'pink film', 'pink movies', 'pink action',
           'pink serije', 'pink soap', 'pink romance', 'pink thriller', 'pink horror', 'pink western', 'pink comedy',
           'pink classic', 'pink crime', 'pink sci-fi', 'pink family', 'pink world cinema', 'nova series', 'rtl passion',
           'rtl crime', 'sci-fi', 'sci fi', 'ha ha', 'lol', 'diva', 'm1 film', 'timeless dizi', 'rts drama') \
       or nm in ('star',):
        return 'Filmovi'
    # hrvatska nacionalni
    if (cc == 'hr' and nm in ('nova tv', 'rtl', 'rtl 2', 'rtl adria', 'rtl living', 'doma tv', 'n1', 'nova m', 'tv sabor',
                                'laudato tv', 'maria vision međugorje', 'zdrava tv', 'ictbusiness tv')) \
       or nm in ('rtl croatia world', 'doma tv', 'rtl adria') \
       or (cc == 'bh' and nm in ('rtl', 'rtl 2', 'rtl living', 'nova tv', 'nova m', 'laudato tv', 'maria vision tv')):
        return 'Hrvatska'
    # lokalne
    if has(nm, 'kanal ri', 'osječka', 'slavonska tv', 'mreža tv', 'tv jadran', 'tv dalmacija', 'tv zapad', 'vtv',
           'plava vinkov', 'sbtv', 'aurora tv', 'jabuka tv', 'libertas', 'rtv hb', 'z1', 'otv', 'novosadska', 'sremska',
           'tv 5 užice', 'jefimija', 'tv k-1', 'tv k23', 'kruševac', 'leskovac', 'tv most', 'palma', 'pančevo', 'santos',
           'trstenik', 'tv va plus', 'tv melos', 'novi pazar', 'belle amie', 'studio b', 'rtv 1', 'rtv 2', 'una tv',
           'ntv ic', 'posavina', 'tropik', 'rtvis', 'kanal 6', 'agro tv', 'sos kanal'):
        return 'Lokalne TV postaje'
    # vijesti
    if has(nm, 'euronews', 'cnn', 'bbc news', 'sky news', 'al jazeera', 'bloomberg', 'cnbc', 'france 24', 'deutsche welle',
           'dw engleski', 'trt world', 'cgtn', 'cctv', 'informer', 'vesti', 'kurir', 'blic tv', 'tanjug', 'newsmax',
           'insajder', 'current time', 'b92', 'n1') and cc != 'hr':
        return 'Vijesti'
    if has(nm, 'euronews', 'cnn', 'al jazeera', 'bloomberg', 'cnbc', 'france 24', 'dw engleski', 'trt world', 'cgtn', 'sky news'):
        return 'Vijesti'
    return 'Ostalo (Srbija, BiH, strani)'

rows = list(csv.DictReader(open(src, encoding='utf-8')))
red = {'Hrvatska':0,'Sport':1,'Filmovi':2,'Dokumentarni':3,'Glazba':4,'Crtići':5,'Lokalne TV postaje':6,'Vijesti':7,'Radio':8,'Ostalo (Srbija, BiH, strani)':9,'18+':10}
out = []
for r in rows:
    k = kategorija(r['tvg-id'], r['name'])
    drz = {'hr':'Hrvatska','rs':'Srbija','bh':'BiH'}.get(r['tvg-id'].rsplit('.',1)[-1], '')
    out.append((red[k], k, r['name'].split(' - ',1)[-1], r['tvg-id'], drz, r['logo_url']))
drz_red = {'Hrvatska':0,'Srbija':1,'BiH':2}
out.sort(key=lambda x:(x[0], drz_red.get(x[4],3), x[2].lower()))
with open(dst, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow(['kategorija','naziv','tvg-id','izvor','logo_url'])
    for o in out: w.writerow(o[1:])
c = collections.Counter(o[1] for o in out)
for k,_ in sorted(red.items(), key=lambda x:x[1]): print(c[k], k)
print(sum(c.values()))
