#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json (scenes, voice starts, subtitles, credits) and audio/cues.json.
Works Town Ep. 2, Wittenoom: cold open (the playground caption → the warning sign, held in silence); the Works Town title ("This is Works Town."
starts 1.2 s into the clip, as the tag lands); then each chapter opens on its year board being nailed to the iron.
Shot values: a dict (one scene for the line), or cont(...) to keep the previous scene and add items. 'at': seconds after the line starts, or a negative fraction of it."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.path.join(D, 'audio/vo/dur.json')))
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 16.0, 1.2
PRE_CARD, CARD_LEAD = 0.5, 1.15
QUIET = {'h03', 'h06', 'b05', 'r06', 'a07', 'k05', 'k08', 'f07', 'w06', 'w09', 't07', 'c08', 'l05', 'l06', 'n05', 'n10', 'n12'}
PAUSE = {'h04': 2.8}   # the warning sign, held in silence

def I(k, **o): return dict(k=k, **o)
def cont(**k): return dict(cont=True, **k)
def ST(text, at=.3, x=1540, y=200, s=64, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=110, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
NAA = lambda ctl, desc: f'{desc} · NAA: {ctl} (PUBLIC DOMAIN)'
def pr(img, tag, cap, **k): return dict(type='print', img=img, tag=tag, cap=cap, **k)
def hero(img, tag, cap=None, **k): return dict(type='hero', img=img, tag=tag, cap=cap, **k)
def pair(Lp, Rp, tag, **k): return dict(type='pair', L=Lp, R=Rp, tag=tag, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
FULL = [0, 0, 1920, 1080]
WB, MB, CB, RW = 'ANIB, R WOLDENDORP', 'ANIB, MIKE BROWN', 'ANIB, CLIFF BOTTOMLEY', 'COMMONWEALTH PHOTOGRAPH'
T = {  # source tags
 'n11660800': NAA('A1200, L58067', WB), 'n11660801': NAA('A1200, L58068', WB), 'n11456004': NAA('A1200, L58069', WB), 'n11456005': NAA('A1200, L58070', WB),
 'n11377763': NAA('A1200, L58071', WB), 'n11137473': NAA('A1200, L39803', RW), 'n11849670': NAA('A1200, L55405', MB), 'n30922456': NAA('A1200, L55406', MB),
 'n11849687': NAA('A1200, L55407', MB), 'n11849672': NAA('A1200, L55408', MB), 'n11849658': NAA('A1200, L51452', CB), 'n11849659': NAA('A1200, L51508', CB),
 'n11849660': NAA('A1200, L51509', CB), 'n11849661': NAA('A1200, L51514', CB), 'n11933553': NAA('A1200, L51517', CB),
 'n11849678': NAA('A1500, K13059', RW), 'n11849679': NAA('A1500, K13076', RW), 'n11849692': NAA('A1500, K13054', RW), 'n11849693': NAA('A1500, K14721', RW),
 'n11933728': NAA('A1500, K13057', RW), 'n11933731': NAA('A1500, K13099', RW), 'n11933765': NAA('A1500, K13058', RW), 'n11933771': NAA('A1500, K13101', RW),
 'n7462867': NAA('A1200, L14577', RW), 'n11167671': NAA('A1200, L14578', RW), 'n8575932': NAA('K1131, W1284A', RW), 'n8575935': NAA('K1131, W1284D', RW),
 'n8575936': NAA('K1131, W1284E', RW), 'n8575938': NAA('K1131, W1284G', RW), 'n8575944': NAA('K1131, W1284N', RW), 'n9716965': NAA('B4498, 155D2', 'GORDON DE\'LISLE'),
 'c_mine66': 'PHOTO: LINDSAYBRIDGE (CC BY 2.0)', 'c_ad': 'PHOTO OF THE ADVERTISEMENT: CELEBRATING SUBURBIA (CC BY-SA 4.0)',
 'c_ct325': 'PHOTO: WILFORD PELOQUIN (CC BY 2.0)', 'c_ct327': 'PHOTO: WILFORD PELOQUIN (CC BY 2.0)', 'c_ct328': 'PHOTO: WILFORD PELOQUIN (CC BY 2.0)',
 'c_ct329': 'PHOTO: WILFORD PELOQUIN (CC BY 2.0)', 'c_ct330': 'PHOTO: WILFORD PELOQUIN (CC BY 2.0)', 'c_ct331': 'PHOTO: WILFORD PELOQUIN (CC BY 2.0)',
 'c_warn': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)', 'c_warnb': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)', 'c_tail2': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)', 'c_doc': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)',
 'c_doc2': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)', 'c_gem': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)', 'c_conv': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)', 'c_conv2': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)',
 'c_road': 'PHOTO: FIVE YEARS (CC BY-SA 3.0)', 'c_tailings': 'WIKIMEDIA COMMONS (PUBLIC DOMAIN)', 'c_island': 'WIKIMEDIA COMMONS (PUBLIC DOMAIN)', 'c_quonset': 'WIKIMEDIA COMMONS (PUBLIC DOMAIN)',
 'c_tree': 'WIKIMEDIA COMMONS (PUBLIC DOMAIN)', 'c_airport': 'WIKIMEDIA COMMONS (CC BY 4.0)', 'c_town': 'PHOTO: WHINGING POM (CC BY-SA 2.0)', 'c_blue': 'PHOTO: JOHN HAYMAN (PUBLIC DOMAIN)',
 'c_bluet': 'PHOTO: JOHN HAYMAN (PUBLIC DOMAIN)', 'c_hamgorge': 'PHOTO: MULIANY (CC BY-SA 4.0)', 'c_spinifex': 'PHOTO: MULIANY (CC BY-SA 4.0)', 'c_hamers': 'PHOTO: BARRY T COLES (PUBLIC DOMAIN)',
 'c_hamers90': 'NASA, FROM ORBIT, APRIL 1990 (PUBLIC DOMAIN)', 'c_dales': 'PHOTO: GYPSY DENISE (CC BY-SA 4.0)', 'c_topo': 'GEOSCIENCE AUSTRALIA (CC BY 4.0)',
}
P = lambda img, cap, **k: pr(img, T[img], cap, **k)
H = lambda img, cap=None, **k: hero(img, T[img], cap, **k)
side = lambda img, cap, **k: dict(img=img, cap=cap, **k)
NAAPD = 'NATIONAL ARCHIVES OF AUSTRALIA (PUBLIC DOMAIN)'
CH = {'ban': ('BEFORE', 'Banjima Country', '', 0), 'c37': ('1937', 'The blue rock', '', 1), 'c50': ('1950', 'The first advertisement', '', 2), 'c51': ('1951', 'Sent on a contract', '', 3),
      'c61': ('1961', 'The families', '', 4), 'warn': ('1966', 'The warnings', '', 5), 'c69': ('1969', 'The second advertisement', '', 6), 'c88': ('1988', 'The court', '', 7),
      'c22': ('2022', 'The last residents', '', 8), 'now': ('NOW', 'The third sign', '', 9)}
SPLIT = dict(type='split', at={})
S = {
 # ── cold open ──
 'h01': P('n11377763', 'Playground, Wittenoom Gorge · 1966', fib=.25),
 'h03': dict(type='wall', tag=NAAPD, fib=.3, photos=[dict(img='n11660800', x=420, y=470, w=520, h=520, r=-2, at=.1, cap='MAIN STREET · 1966'),
        dict(img='n11456004', x=980, y=490, w=520, h=520, r=1.5, at=-.3, cap='COMPANY HOMES · 1966'), dict(img='n11660801', x=1530, y=470, w=520, h=520, r=-1, at=-.55, cap='WITTENOOM HOTEL · 1966')],
        cam=[[0, 960, 540, 1.0, 0], [12, 980, 520, 1.05, 0]]),
 'h04': H('c_warn', 'State government warning sign, Wittenoom · 2011', box=FULL, z=[1.0, 1.12], noflash=1),
 'h05': dict(type='wall', tag=NAAPD + ' · PHOTO: FIVE YEARS (CC BY-SA 3.0)', fib=.35, photos=[dict(img='n11456005', x=440, y=480, w=560, h=540, r=-2, at=.1, cap='THE SCHOOL · 1966'),
        dict(img='n11849670', x=1000, y=500, w=520, h=480, r=1.5, at=-.35, cap='WITTENOOM GORGE · 1966'), dict(img='c_conv', x=1520, y=480, w=480, h=480, r=-1.5, at=-.8, cap='THE OLD CONVENT · 2010', grade='m')],
        cam=[[0, 960, 540, 1.0, 0], [14, 960, 520, 1.05, 0]]),
 'h06': dict(type='ad', mode='three', ats=[.1, -.25, -.4], tag=NAAPD + ' · CELEBRATING SUBURBIA (CC BY-SA 4.0) · FIVE YEARS (CC BY-SA 3.0)'),
 'h06b': H('c_mine66', 'Blue asbestos mine, Wittenoom · 30 Sept 1966', box=FULL, z=[1.0, 1.08], fib=.4),
 # ── Banjima Country ──
 'b02': dict(type='map', mode='pilbara', banjima=-.55, places=[dict(id='wit', at=.4, hl=1), dict(id='hedland', at=.2)], perth=-.2,
        items=[ST('NGAMBIGUNHA', at=-.8, x=1380, y=860, s=56)]),
 'b03': pair(side('c_hamgorge', 'Hamersley Gorge · photo 2017', grade='m'), side('c_dales', 'Dales Gorge, Karijini · photo', grade='m', at=-.45), 'PHOTOS: MULIANY · GYPSY DENISE (CC BY-SA 4.0)'),
 'b04': H('c_spinifex', 'Spinifex country, Hamersley Range', box=FULL, z=[1.0, 1.07]),
 'b05': H('c_hamers90', 'The Hamersley Range from orbit · April 1990', box=FULL, z=[1.0, 1.1], items=[ST('1917', at=.4, x=1560, y=180, s=70)]),
 # ── 1937 ──
 'r02': P('n7462867', 'Asbestos workings, Wittenoom Gorge · 1952'),
 'r03': pair(side('c_blue', 'Crocidolite, blue asbestos', grade='m'), side('c_bluet', 'Its fibres, teased apart', grade='m', at=-.35), 'PHOTOS: JOHN HAYMAN (PUBLIC DOMAIN)', fib=.2),
 'r04': P('n11167671', 'The mill, Wittenoom Gorge · 1952', items=[ST('1943', at=.5, x=1600, y=190, s=70), ST('CSR', at=-.45, x=1600, y=880, s=90, seed=2)]),
 'r06': P('n9716965', 'Wittenoom Gorge · 1945', grade='s'),
 # ── 1950 ──
 'a02': P('n11137473', 'Wittenoom Gorge, the company town · 1961', items=[ST('2 MAY 1950', at=-.45, x=1560, y=190, s=58), ST('WITTENOOM GORGE', at=-.82, x=1500, y=880, s=52, seed=2)]),
 'a03': dict(type='wall', tag=NAAPD, fib=.2, photos=[dict(img='n8575944', x=420, y=480, w=520, h=440, r=-2, at=.1, cap='WITTENOOM GORGE · 1950'),
        dict(img='n11849661', x=970, y=500, w=500, h=480, r=1.5, at=-.3, cap='WITTENOOM GORGE · 1965'), dict(img='n11660800', x=1520, y=480, w=500, h=480, r=-1, at=-.6, cap='MAIN STREET · 1966')],
        cam=[[0, 960, 540, 1.0, 0], [12, 960, 520, 1.05, 0]]),
 'a04': P('n11660801', 'The Wittenoom Hotel beer garden · 1966', fib=.2),
 'a06': dict(type='map', mode='pilbara', tropic=.3, places=[dict(id='wit', at=0, hl=1), dict(id='hedland', at=0), dict(id='roebourne', at=0, left=1)],
        items=[ST('MODEL MINING TOWN', at=-.6, x=1380, y=860, s=52)]),
 'a07': P('n11849670', 'Wittenoom Gorge · 1966', fib=.3, items=[CT(900, 'PEOPLE, SAID THE CAPTION', pre='~', at=-.3, x=1640, y=900, s=110)]),
 # ── 1951 ──
 'k02': dict(type='slips'),
 'k03': P('n8575932', 'Wittenoom Gorge · 1950', fib=.3),
 'k04': dict(type='map', mode='route', flip=-.8, on=-.98), 'k05': cont(),
 'k06': P('n11849687', 'The mill, Wittenoom Gorge · 1966', fib=.8),
 'k07': dict(type='slips', fall=.1),
 'k08': P('n30922456', 'The mill sheds, Wittenoom Gorge · 1966', fib=.6, items=[CT(7000, 'WORKED FOR THE COMPANY', pre='~', at=-.35, x=1640, y=900, s=110)]),
 # ── 1961 ──
 'f02': dict(type='dots', img='n11137473', tag='CENSUS, 30 JUNE 1961'),
 'f03': cont(big=0),
 'f04': pair(side('n11933553', 'The rock pool, Wittenoom Gorge · 1965'), side('c_conv2', 'The old convent · photo 2010', grade='m', at=-.45), NAAPD + ' · PHOTO: FIVE YEARS (CC BY-SA 3.0)', fib=.35),
 'f05': pair(side('n11456005', 'Mrs Bernice Modic and her class · 1966'), side('n11456004', 'Mrs Tom McLeod, Mrs Arthur Lloyd and Rebel · 1966', at=-.5), 'ANIB, R WOLDENDORP · NAA: A1200, L58069–70 (PUBLIC DOMAIN)', fib=.4),
 'f06': P('n11849679', 'The road through Wittenoom Gorge · 1965', fib=.7, grade='s'),
 'f07': P('n11377763', 'Playground, Wittenoom Gorge · 1966', fib=.9),
 # ── 1966 warnings ──
 'w02': dict(type='timeline', pins=[.3, -.45, -.8], pre=0), 'w03': cont(), 'w04': cont(), 'w05': cont(), 'w06': cont(), 'w07': cont(), 'w08': cont(), 'w09': cont(),
 # ── 1969 ──
 't02': P('n11933771', 'The entrance to Wittenoom Gorge · 1965'),
 't04': cont(),
 't05': dict(type='wall', tag='PHOTOS: WILFORD PELOQUIN (CC BY 2.0)', fib=.3, photos=[dict(img='c_ct325', x=420, y=480, w=520, h=460, r=-2, at=.1, cap='WITTENOOM GORGE · 1969', grade='s'),
        dict(img='c_ct328', x=990, y=500, w=520, h=440, r=1.5, at=-.4, cap='THE OLD MILL · 1969', grade='s'), dict(img='c_ct329', x=1530, y=480, w=480, h=420, r=-1, at=-.7, cap='WITTENOOM GORGE · 1969', grade='s')],
        cam=[[0, 960, 540, 1.0, 0], [12, 960, 520, 1.05, 0]]),
 't06': pair(side('c_airport', 'Wittenoom Gorge airport from the air · 1974', grade='s'), side('c_doc2', 'Doc Holiday\'s Café · photo 2010', grade='m', at=-.5), 'WIKIMEDIA COMMONS (CC BY 4.0) · PHOTO: FIVE YEARS (CC BY-SA 3.0)'),
 't07': P('n11849692', 'Blue asbestos mine, Wittenoom Gorge · 1965', fib=.5),
 # ── 1988 ──
 'c02': typ(['1988'], s=200, hl=0, img='n11849672', at=.2, fib=.3),
 'c03': typ(['VICTORIA · 1988', 'A JURY', 'PUNITIVE DAMAGES'], s=86, step=1.6, hl=2, img='n11849672', at=-.15),
 'c04': typ(['SUPREME COURT OF W.A.', 'AUGUST 1988', 'FOR THE WORKERS'], s=86, step=1.1, hl=1, img='n11849687', at=.2),
 'c05': P('n11849693', 'Asbestos bound for market, Wittenoom Gorge · 1966'),
 'c06': dict(type='split', at={'csr': .1, 'aba': .35, 'sugar': -.55, 'ltd': -.8}), 'c07': cont(), 'c08': H('c_tail2', 'Mine tailings, Wittenoom · 2010', box=FULL, z=[1.0, 1.1], fib=.4),
 # ── 2022 ──
 'l02': H('c_road', 'The road sign, name removed · photo 2010', box=FULL, z=[1.0, 1.08], items=[ST('2007', at=-.55, x=1560, y=190, s=70)]),
 'l03': dict(type='erase', steps=[dict(v='~100', lab='1979', at=.0), dict(v='6', lab='2015', at=-.25), dict(v='4', lab='2017', at=-.48), dict(v='3', lab='2018', at=-.7), dict(v='2', lab='2021', at=-.85)]),
 'l04': typ(['24 MARCH 2022', 'WITTENOOM CLOSURE BILL'], s=86, step=.9, hl=0, img='c_town', at=.2),
 'l05': cont(),
 'l06': H('c_island', 'A traffic island, Wittenoom · photo', box=FULL, z=[1.0, 1.08], items=[ST('MAY 2023', at=.4, x=1560, y=190, s=64)]),
 # ── now ──
 'n02': dict(type='ad', mode='sign', tag='PHOTO: FIVE YEARS (CC BY-SA 3.0)', fib=.5),
 'n03': dict(type='map', mode='zone', zone=.1, items=[CT(46000, 'HECTARES · BANJIMA NATIVE TITLE LAND', post='+', at=-.4, x=1420, y=880, s=120)]),
 'n04': H('c_tailings', 'Asbestos tailings, Wittenoom Gorge', box=FULL, z=[1.0, 1.1], fib=.5),
 'n05': H('c_hamgorge', 'Hamersley Gorge, Banjima Country · photo 2017', box=FULL, z=[1.02, 1.1], grade='m'),
 'n06': typ(['24 FEBRUARY 2026', 'FEDERAL COURT · VID198/2026', '$1.5 BILLION (REPORTED)'], s=78, step=1.4, hl=0, img='c_dales', at=.1),
 'n07': H('c_tail2', 'Mine tailings, Wittenoom · 2010', box=FULL, z=[1.04, 1.12], items=[ST('1 · CLEAN-UP', at=.3, x=1520, y=170, s=52), ST('2 · COMPENSATION', at=-.85, x=1520, y=290, s=52, seed=2)]),
 'n09': P('n11456005', 'The school playground, Wittenoom Gorge · 1966', items=[CT(1200, 'DEATHS, AT LEAST · NAA, 2022', at=.2, x=1620, y=900, s=120)]),
 'n10': H('c_warnb', 'The warning sign · 2011', box=FULL, z=[1.02, 1.1], grade='m'),
 'n11': dict(type='ad', mode='three', ats=[.1, -.33, -.62], tag=NAAPD + ' · CELEBRATING SUBURBIA (CC BY-SA 4.0) · FIVE YEARS (CC BY-SA 3.0)'),
 'n12': H('c_spinifex', 'Banjima Country · photo', box=FULL, z=[1.0, 1.08]),
 'n13': H('c_hamers', 'The Hamersley Range', box=FULL, z=[1.0, 1.06], darken=1),
 'n14': typ(['NEXT TIME ON WORKS TOWN', 'FORD GEELONG'], s=90, step=.9, hl=1),
}
# timeline events after w02 (pins and the mine bar), set relative to their own lines in the loop
TL = {'w04': ('pin', 3), 'w05': ('pin', 4), 'w07': ('pin', 5), 'w03': ('run', None), 'w08': ('why', None)}
# ── timeline ──
scenes, subs, voice, cues, ledger = [], [], [], [], []
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
t = 0.4; prev_ch = None; title_t = None
CARDS = {l['id']: l.get('card') for l in L}
for l in L:
    lid, ch = l['id'], l['chapter']
    if CARDS.get(lid):   # a silent quote card
        c = CARDS[lid]; kind = c.get('kind')
        if kind == 'ad': add(dict(type='ad', mode='gov', q=c['q'], src=c['src'], tag='ANIB, R WOLDENDORP · ' + c['src'] + ' (PUBLIC DOMAIN)', fib=.3, vd=c['hold']), t)
        elif kind == 'ad2': add(dict(type='ad', mode='tour', q=c['q'], src=c['src'], tag=T['c_ad'], vd=c['hold']), t)
        else: add(dict(type='card', q=c['q'], who=c['who'], role=c['role'], src=c['src'], img={'h02': 'n11377763', 'r05': 'n7462867', 'n08': 'c_hamgorge'}.get(lid, 'n11137473')), t)
        cues.append(dict(k='paper', t=round(t, 3))); t += c['hold'] + .9; prev_ch = ch; continue
    d = DUR[lid]
    if ch != prev_ch and ch in CH:   # the chapter's year tag carries its first line
        t += PRE_CARD; yr, title, yrs, idx = CH[ch]
        add(dict(type='tag', year=yr, title=title, years=yrs, idx=idx, line=lid), t); cues.append(dict(k='tag', t=round(t + .45, 3)))
        vt = t + CARD_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d)); subs.append(dict(t0=round(vt, 3), t1=round(vt + d, 3), text=' · '.join(l['subs'])))
        t = max(vt + d + .9, t + 3.8); prev_ch = ch; continue
    prev_ch = ch; vt = t
    if lid == 'h07':   # "This is Works Town." — the title clip starts TAG_IN s before the line, so the words land as the tag catches
        t0 = round((vt + .2) * 30) / 30; title_t = t0; vt = t0 + TAG_IN; add(dict(type='title'), t0)
        voice.append(dict(id=lid, t=round(vt, 3), d=d)); cues.append(dict(k='title', t=t0)); t = t0 + TITLE + .3; continue
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
        rt = round(vt - last['t0'], 3)
        if lid in TL:
            k_, i_ = TL[lid]
            if k_ == 'pin': last['pins'] += [None] * (i_ + 1 - len(last['pins'])); last['pins'][i_] = rt + .2
            elif k_ == 'run': last['run'] = rt + .1
            elif k_ == 'why': last['why'] = rt + .1
        if lid == 'w07': last['stop'] = round(rt + d * .7, 3)
        if lid == 'f03': last['big'] = rt + .3
        if lid == 'c07': last['at']['sg'] = rt + .4
        if lid == 'k05': last['flip'] = rt; last['on'] = rt + .4
        if lid == 't04': last.setdefault('items', []).append(dict(k='stamp', text='£77/10/0 · BEFORE FEB 1966', x=1420, y=150, s=50, at=rt + .5, rot=-3))
        if lid == 'l05': last.setdefault('items', []).append(dict(k='stamp', text='8 SEPTEMBER 2022 · THE LAST RESIDENT LEAVES', x=960, y=860, s=46, at=rt + .3, rot=-2, seed=3))
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d
        if 'from_' in sc: sc['from'] = sc.pop('from_')
        add(sc, max(0.0, vt - .25))
    voice.append(dict(id=lid, t=round(vt, 3), d=d))
    if any(l['subs']):
        tot = sum(len(s) for s in l['subs']); a = vt
        for s in l['subs']:
            b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (QGAP if lid in QUIET else GAP) + PAUSE.get(lid, 0)
end = add(dict(type='end', img='c_hamgorge', grade='m'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
CREDITS = ['Wittenoom: The Asbestos Town Australia Advertised',
           'PHOTOGRAPHS · NATIONAL ARCHIVES OF AUSTRALIA: AUSTRALIAN NEWS AND INFORMATION BUREAU AND COMMONWEALTH PHOTOGRAPHERS (PUBLIC DOMAIN)',
           'WILFORD PELOQUIN · LINDSAYBRIDGE · FIVE YEARS · WHINGING POM · CELEBRATING SUBURBIA · MULIANY · GYPSY DENISE · JOHN HAYMAN · BARRY T COLES · NASA',
           '(CC BY / CC BY-SA / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'MAPS · NATURAL EARTH (PUBLIC DOMAIN) · GEOSCIENCE AUSTRALIA (CC BY 4.0)',
           'SOURCES · NATIONAL ARCHIVES OF AUSTRALIA · AUSTRALIAN ASBESTOS NETWORK · ASBESTOS DISEASES SOCIETY OF AUSTRALIA · ASEA · NATIONAL INDIGENOUS TIMES · CSR LIMITED',
           'WE ACKNOWLEDGE THE BANJIMA PEOPLE, TRADITIONAL OWNERS OF THE COUNTRY IN THIS FILM, AND PAY OUR RESPECTS TO THEIR ELDERS, PAST AND PRESENT.',
           'MUSIC · ORIGINAL SCORE']
film = dict(need=['c_ad', 'c_warn', 'c_topo', 'n11660800', 'n11456004', 'n11660801'], dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS, ledger=ledger)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'print', 'pair') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
    if s['type'] == 'ticket' and s.get('stampText'): a = s.get('stampAt', -.45); cues.append(dict(k='stamp', t=round(s['t0'] + (a if a >= 0 else -a * s['vd']), 3)))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title at {title_t} (frame {round(title_t * 30)})')
for s in scenes:
    if s['type'] == 'tag': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['year']} · {s['title']}")
