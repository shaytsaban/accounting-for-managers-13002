# The terms of the boards, the opening page of every board, the checks, and the export to the deck. TMX and GAGS come from the files of the lesson.
def th_hits(t, keys):
    used, out = [], {}
    for w_, k_ in sorted(((w_, k_) for k_ in keys for w_ in {*TMX[k_][5], TMX[k_][0]}), key=lambda x: -len(x[0])):
        for m in re.finditer(re.escape(w_) + '(?![א-ת])', t):
            a_, z_ = m.span()
            if any(a_ < y_ and z_ > x_ for x_, y_ in used) or (a_ and re.match('[א-ת]', t[a_ - 1]) and not re.match('[והבלכמש]', t[a_ - 1])): continue
            used.append((a_, z_))
            if k_ not in out or out[k_][0] > a_: out[k_] = (a_, z_)
    return out


_AR = re.compile(r'(?:(?<!\S)-)?\(?\d[\d,.]*%?\)?(?: [-+=×] \(?\d[\d,.]*%?\)?)+')


def iso(t):
    return ''.join(x if x.startswith('<') else _AR.sub(lambda m: (lambda e: f'<bdi dir="ltr">{e}</bdi>' + m.group()[len(e):])(m.group().rstrip('.,')), x) for x in re.split(r'(<[^>]+>)', t))


def chkb(b, t):
    for m in re.finditer(_AR, re.sub(r'<[^>]+>', '', t)):
        e = m.group().rstrip('.,')
        if '=' not in e: continue
        P_ = [-nev(p) if re.fullmatch(r'\([\d,.]+\)', p.strip()) else nev(p) for p in e.split('=')]   # a figure in parentheses is negative
        assert max(P_) - min(P_) < 1e-6, (b.key, e)


def fly5(b):
    """Lesson 5: a figure of the question is marked in the data at the moment it is written, and travels from there to its place on the paper.
    A figure that was found on an earlier page travels from its stage, in the strip above the drawing."""
    dg = lambda t: set(re.findall(r'\d[\d,]*\d%?|\d%?', re.sub(r'\d{1,2}\.\d{1,2}(\.\d{4})?', ' ', t)))
    rw = {CLN(str(r[0])): dg(' '.join(str(c) for c in r[1:])) for r in (b.rows or ((), ()))[1]}
    KV = {u: rw.get(u) or ((dg(b.claims[int(u[-1]) - 1]) if b.claims else set()) if re.fullmatch(r'טענה \d', u) else dg(u)) for s_ in b.steps for u in s_['u'] if u != 'Q'}
    n = 0
    seen, flown, res, k = set(), set(), {}, 0
    for i, s_ in enumerate(b.steps):
        if s_.get('pg'): seen, flown = set(), set()
        k = s_.get('k', k)
        now = [u for u in s_['u'] if u in KV]
        rec = [u for q in b.steps[max(0, i - 2):i][::-1] if not s_.get('pg') for u in q['u'] if u in KV]
        fl, t_ = [], re.sub('<[^>]+>', '', s_['t'])
        side = [x for x in (s_.get('sd') or {}).get('h', [])]
        for x in side + s_['h']:
            if x[0] != 'w': continue
            one = re.fullmatch(r'[(+]?(\d[\d,.]*%?)\)?', x[3])
            for v in [one[1]] if one else [m.rstrip(',') for m in dg(x[3])]:
                if v in seen and not any(v in KV[u] and (u, v) not in flown for u in now): continue
                long_ = len(re.sub(r'\D', '', v)) > 2
                calc = re.search(r'= \(?' + re.escape(v) + r'(?![\d,]*\d)', t_)
                c = [u for u in now if v in KV[u] and (u, v) not in flown] or ([u for u in rec if v in KV[u] and (u, v) not in flown] if v not in seen and not calc else [])
                d = c[0] if c else None
                if d is None and v not in seen and long_:
                    old = [a for a, f in res.items() if a < k and v in dg(f)]
                    if old: d = -(old[-1] + 1)
                    elif not calc:
                        c = [u for u in KV if v in KV[u]]
                        if len(c) == 1: d = c[0]
                if d is None: continue
                if isinstance(d, str):
                    flown.add((d, v))
                    if d not in s_['u']: s_['u'] = s_['u'] + [d]
                if one:
                    q = tw(x[3], x[4])
                    fl.append([d, round(x[1] + (0 if x[6] == 'c' else -q / 2 if x[6] == 'r' else q / 2), 1), round(x[2] - x[4] * .42, 1), v, x[5]])
        for x in side + s_['h']:
            if x[0] == 'w': seen |= {v for v in dg(x[3])}
        if fl: s_['fl'] = fl[:4]
        n += len(s_.get('fl', []))
        for a, f in s_.get('f', {}).items(): res[a] = f
    return n


# ---- the pencil course: a slide that has a board gives its place to the board. What stands only on the slide, a definition or a closing rule, goes over to a help card
STAY = {'s-ind', 's-pr2', 's-wcall'}   # a definition and two summary tables: the slide itself is shown, and the board after it
SLI = {x['id']: j for j, x in enumerate(SL)}
LIVES = lambda sl: 'xlq' in sl['body'] or 'class="sheet' in sl['body']
FROMS = []


def pens(b):
    """The slides of a board, in the order of the deck: 1 = the board is shown in its place, 2 = the same solution goes on, 0 = the slide stays."""
    o, n = {}, 0
    for i in sorted(b.sids, key=SLI.get):
        o[i] = 0 if i in STAY or not b.auto or LIVES(SL[SLI[i]]) else 2 if n else 1
        n += o[i] == 1
    return o


def from_slides(b):
    pl = lambda t: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', t)).strip()
    have = set(re.findall('[א-ת]{3,}', pl(' '.join([s_['t'] for s_ in b.steps] + [x[3] for s_ in b.steps for x in s_['h'] if x[0] in 'wt'] + [c['t'] + ' ' + c['b'] for c in b.side] + b.story))))
    cov = lambda t: (lambda w: sum(q in have or q[1:] in have for q in w) / len(w) if w else 1)(re.findall('[א-ת]{3,}', pl(t)))
    bare = lambda t: re.sub(r'</?(?:span class="term"|button)[^>]*>', '', re.sub(r'<span class="term"[^>]*>(.*?)</span>', r'\1', t))
    dfs, bds = [], []
    for i, k in pens(b).items():
        if not k: continue
        h = SL[SLI[i]]['body']
        for n_, p_ in re.findall(r'<b class="dn">(.*?)</b><p>(.*?)</p>', h, re.S):
            if cov(n_ + ' ' + p_) < .8 and not any(c['k'] == 'dfn' and pl(n_) in c['t'] for c in b.side): dfs.append((pl(n_), bare(p_)))
        for c_, t_ in re.findall(r'<div class="((?:st )?(?:band|rule|pun)[^"]*)"[^>]*>(.*?)</div>', h, re.S):
            q = pl(t_)
            if 'wfex' in c_ or q.startswith(('דוגמה', 'תשובה', 'הערה', 'הדוגמה', 'חברת')) or ('מי ש' in q and 'מקבל' in q) or cov(t_) >= .7: continue
            bds.append(bare(re.sub(r'^\s*<b>[^<]*:</b>\s*', '', t_)))
    b.side[:0] = [dict(k='dfn', at=1, t=f'📖 {n_}', b=f'<p>{p_}</p>') for n_, p_ in dfs]
    if bds: b.side.append(dict(k='sum', at=len(b.steps), t='📌 לזכור', b=''.join(f'<p>{t_}</p>' for t_ in bds)))
    FROMS.extend([(b.key, 'dfn', n_, pl(p_)) for n_, p_ in dfs] + [(b.key, 'sum', '', pl(t_)) for t_ in bds])


OUTB = {}
NFLY = sum(fly5(b) for b in PBS) if LESSON == 5 else 0
if LESSON == 5: print('figures that travel', NFLY, 'stops', sum(1 for b in PBS for s_ in b.steps if s_.get('q')), 'boards with stages', sum(hasattr(b, 'stg') for b in PBS))
for b in PBS:
    src = ' | '.join(b.story + (b.claims or []) + [q for _, q in b.q] + (b.opts or []) + [str(c) for r in (b.rows or ((), ()))[1] for c in r] + [re.sub('<[^>]+>', '', s_['t']) for s_ in b.steps] + [h_[3] for s_ in b.steps for h_ in s_['h'] if h_[0] in 'wt'])
    KS = [k for k, _ in sorted(th_hits(src, list(TMX)).items(), key=lambda x: x[1][0])]
    GI = {k: i for i, k in enumerate(KS)}

    def mk(t):
        o, k0 = '', 0
        for k_, (a_, z_) in sorted(th_hits(t, KS).items(), key=lambda x: x[1][0]): o += t[k0:a_] + f'<i data-g="{GI[k_]}">{t[a_:z_]}</i>'; k0 = z_
        return TX(o + t[k0:])
    # the data of the step: a row, a claim, or words of the story
    ids = {'Q': 0}
    labs = [CLN(str(r[i])) for r in (b.rows or ((), ()))[1] for i in ((0, 2) if len(r) == 4 and len(b.rows[0]) == 4 and b.rows[0][1] == U else (0,)) if r[i]]
    subs = []
    qtx = ' '.join(q for _, q in b.q)
    for s_ in b.steps:
        for u in s_['u']:
            if u not in ids and u not in labs and u not in '\n'.join(b.story) and u in qtx: ids[u] = 0   # words of the question itself
            if u not in ids: ids[u] = len(ids)
            if ids[u] and u not in labs and not re.fullmatch(r'טענה \d', u) and u not in subs: subs.append(u)
    joined = '\n'.join(b.story)
    for u in subs: assert u in joined, (b.key, u, joined[:200])
    pos = sorted((joined.index(u), u) for u in subs)
    h, k = '', 0
    for p_, u in pos:
        assert p_ >= k, (b.key, 'overlap', u)
        h += mk(joined[k:p_]) + f'<em data-d="{ids[u]}">{mk(u)}</em>'
        k = p_ + len(u)
    h += mk(joined[k:])
    paras = lambda t: ''.join(f'<p>{x}</p>' for x in t.split('\n') if x.strip())

    def tab(marked):
        if not b.rows: return ''
        hd, rs = b.rows
        cel = lambda l, v_: f'<div{f""" data-d="{ids[l]}\"""" if marked and l in ids else ""}><span>{mk(l)}</span><b>{TX(v_)}</b></div>' if l else ''
        if len(hd) == 4 and hd[1] == U:
            cols = [''.join(cel(CLN(r[i]), CLN(r[i + 1])) for r in rs) for i in (0, 2)]
            return '<div class="bd2">' + ''.join(f'<div><h6>{TX(hd[i])}</h6><div class="bdt">{c}</div></div>' for i, c in zip((0, 2), cols)) + '</div>'
        if len(hd) == 2: return f'<div class="bdt{" two" if len(rs) > 8 else ""}" style="--n:{(len(rs) + 1) // 2}">' + ''.join(cel(CLN(r[0]), CLN(r[1])) for r in rs) + '</div>'
        return '<table class="bdtb"><tr>' + ''.join(f'<th>{TX(c)}</th>' for c in [''] + list(hd[1:])) + '</tr>' + ''.join(f'<tr{f""" data-d="{ids[CLN(r[0])]}\"""" if marked and CLN(r[0]) in ids else ""}><td>{mk(CLN(r[0]))}</td>' + ''.join(f'<td>{TX(c)}</td>' for c in r[1:]) + '</tr>' for r in rs) + '</table>'
    cl = lambda marked: '<ol class="cl">' + ''.join(f'<li{f""" data-d="{ids[f"טענה {i + 1}"]}\"""" if marked and f"טענה {i + 1}" in ids else ""}><b>{i + 1}.</b> {mk(c)}</li>' for i, c in enumerate(b.claims)) + '</ol>' if b.claims else ''
    qh = lambda big: ''.join(f'<p class="qq"{"" if big else " data-d=" + chr(34) + "0" + chr(34)}>{f"<b>{l}.</b> " if l else ""}{mk(q)}</p>' for l, q in b.q)
    ol = lambda c='': f'<ol class="op{c}">' + ''.join(f'<li><b>{"אבגדה"[i]}.</b> {mk(o)}</li>' for i, o in enumerate(b.opts)) + '</ol>' if b.opts else ''
    ttl = '❓ השאלה' if b.opts or len(b.q) == 1 else '❓ מה נדרש'
    lone = not (b.story or b.claims or b.rows)   # the whole question is one sentence: a single wide panel
    big = '' if lone else f'<div class="bgr"><h5>📋 {"הטענות" if b.claims else "הנתונים"}</h5>{paras(chr(10).join(mk(x) for x in b.story))}{tab(0)}{cl(0)}</div>'
    big += f'<div class="bgl{" lone" if lone else " opq" if b.opts else ""}"><h5>{ttl}</h5>{qh(1)}{ol()}{f"""<p class="pick">{TX("בחרו תשובה עכשיו. רק אחר כך מתחילים לפתור.")}</p>""" if b.opts else ""}</div>'
    data = f'<h5>📋 השאלה והנתונים</h5>{paras(h)}{tab(1)}{cl(1)}{qh(0)}{ol(" in" if b.claims else "") if b.showopts else ""}<p class="an">✔ {TX(b.ans)}</p>'
    assert b.ans, b.key
    if b.opts: assert re.search(r'תשובה ([אבגדה])\b', b.ans).group(1) == 'אבגדה'[b.a], (b.key, b.ans, b.a)
    N_ = len(b.steps)
    if b.opts: b.steps[-1]['t'] = b.steps[-1]['t'].rstrip('.') + f'. <b>תשובה {"אבגדה"[b.a]}.</b>' if 'תשובה' not in b.steps[-1]['t'] else b.steps[-1]['t']
    prev = []
    for s_ in b.steps:
        tx = ' | '.join([re.sub('<[^>]+>', '', s_['t'])] + [x[3] for x in s_['h'] if x[0] in 'wt'] + [x[3] for x in s_['s'] if x[0] == 'p'] + [u for u in s_['u'] if u in labs])
        g = [GI[k_] for k_, _ in sorted(th_hits(tx, KS).items(), key=lambda x: x[1][0])]
        s_['g'] = g or prev
        if not g and prev: s_['gp'] = 1
        prev = s_['g']
        chkb(b, s_['t'])
        for x in s_['h'] + s_.get('sd', {}).get('h', []):
            if x[0] == 'w':
                chkb(b, x[3])
                for c in x[3]: assert c == ' ' or c in FW, (b.key, c, x[3])
        s_['u'] = [ids[u] for u in s_['u']]
        if 'fl' in s_: s_['fl'] = [[ids[q[0]] if isinstance(q[0], str) else q[0]] + q[1:] for q in s_['fl']]
        s_['t'] = iso(s_['t'])
    from_slides(b)
    for c in b.side: c['b'] = iso(c['b'])
    assert all(c['at'] <= N_ for c in b.side), b.key
    OUTB[b.key] = dict(h=b.h, v=[880, 580], base=[], steps=b.steps, side=b.side, big=big, data=data, t0='',
                       g=[dict(zip('nwdem', (iso(x) for x in TMX[k][:5]))) for k in KS])
    if hasattr(b, 'stg'): OUTB[b.key]['stg'] = b.stg
    PN_ = pens(b)
    for i in b.sids:
        sl = next((x for x in SL if x['id'] == i), None)
        assert sl, (b.key, i)
        assert not sl.get('bk'), i
        sl['bk'] = b.key
        sl['pre'] = f'<button class="bdb" data-bd="{b.key}" data-pen="{PN_[i]}"{"" if b.auto else " data-auto=" + chr(34) + "0" + chr(34)}>✏️ {"פותרים בעיפרון" if i[:2] in ("x-", "h-") else "מסבירים בעיפרון"}</button>'


def boxes(st):
    for x in st['s'] + st['h']:
        if x[0] == 'w': w_, z_, x_, y_, a_, s_ = tw(x[3], x[4]), x[4], x[1], x[2], x[6], x[3]
        elif x[0] in 'pt' and len(x) > 7: w_, z_, x_, y_, a_, s_ = len(x[3]) * x[4] * .49, x[4], x[1], x[2], x[7], x[3]
        else: continue
        l_ = x_ - w_ if a_ == 'r' else x_ - w_ / 2 if a_ == 'c' else x_
        yield (l_, y_ - z_ * .98, l_ + w_, y_ + z_ * .12, s_, x[0])


exec(compile(R('pen_gags.py'), 'pen_gags.py', 'exec'))
BADB = []
for b in PBS:
    acc = []
    for i, st in enumerate(b.steps):
        if st.get('pg'): acc = []
        if i and b.steps[i - 1]['tmp']: acc = [a for a in acc if a[6] != i - 1]
        acc = [a for a in acc if len(a) == 7]
        for q in boxes(st):
            if q[0] < 2 or q[2] > 878 or q[1] < 0 or q[3] > 578: BADB.append(f'{b.key}:{i + 1} outside {[round(v) for v in q[:4]]} {q[4]}')
            for a in acc:
                if q[4] == a[4] and abs(q[0] - a[0]) < 3 and abs(q[1] - a[1]) < 6: continue
                if min(q[2], a[2]) - max(q[0], a[0]) > 3 and min(q[3], a[3]) - max(q[1], a[1]) > 2.5: BADB.append(f'{b.key}:{i + 1} "{q[4]}" on "{a[4]}" ({a[6] + 1})')
            acc.append(q + (i,))
        if 'sd' in st:   # a side calculation leaves with the next click
            for q in boxes(st['sd']):
                if q[0] < 2 or q[2] > 878 or q[1] < 0 or q[3] > 578: BADB.append(f'{b.key}:{i + 1} outside {[round(v) for v in q[:4]]} {q[4]}')
                for a in acc:
                    if min(q[2], a[2]) - max(q[0], a[0]) > 3 and min(q[3], a[3]) - max(q[1], a[1]) > 2.5: BADB.append(f'{b.key}:{i + 1} side "{q[4]}" on "{a[4]}" ({a[6] + 1})')
                acc.append(q + (i, 'sd'))
print('board overlaps', len(BADB))
for x in BADB[:60]: print('  ', x)
_bt = _pj.dumps(OUTB, ensure_ascii=False)
for bad in '—־–…': assert bad not in _bt, (bad, _bt[_bt.index(bad) - 60:_bt.index(bad) + 20])
NBD = len(OUTB)
NBS = sum(len(b.steps) for b in PBS)
EXTRA_CSS = R('board.css') + (R('board_l5.css') if LESSON == 5 else R('board_l6.css') if LESSON == 6 else '')
EXTRA_JS = '<script>window.BD=' + _bt.replace('</', '<\\/') + ';</script>\n<script>\n' + _bj + '</script>\n'
print('boards', NBD, 'steps', NBS, 'KB', len(_bt) // 1024)
print('notes taken over from the slides:', len(FROMS))
for x in FROMS: print('  ', *x, sep=' | ')
print('slides without a board:', [s['id'] for s in SL if not s.get('bk') and s['kind'] in ('slide', 'q') and 'xslide' not in s['cls']])
