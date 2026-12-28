# The lecturer's pencil (lessons 5 and 6). The kit of the boards: a board per idea, exercise and question.
# A board opens on the whole question with all of its data and nothing solved; then one small move a click, in words and then in writing.
# The data come from the slides themselves (REC); every written calculation is evaluated here.
import json as _pj
_bj = R('board.js')
FW = {m.group(1): float(m.group(2)) for m in re.finditer(r"'(.)':\[([\d.]+),'M", _bj)}
NAVY, BLU, RED, GRN, GREY, AMB = '#1b2d55', '#2050c0', '#d4381c', '#12804c', '#66718f', '#b8790a'
BD, BK, PBS = {}, {}, []


def tw(t, z):
    u = z / 10
    return sum((5 if c == ' ' else FW[c] + 1.9) * u for c in t) - 1.9 * u


def nev(t):
    """The value of a written expression: '1,200 - 450', '25%', '2,400 × 25%', '(300)'."""
    t = t.replace(',', '').replace('×', '*').strip()
    t = re.sub(r'([\d.]+)%', r'(\1/100)', t)
    assert re.fullmatch(r'[\d.()+\-* /]+', t), t
    return eval(t)


def same(v, res):
    """v is written as res: a percent, or a number rounded to the digits shown."""
    r = nev(res)
    d = len(res.rstrip('%').split('.')[1]) if '.' in res else 0
    k = 100 if res.endswith('%') else 1
    return abs(v * k - r * k) <= .5 * 10 ** -d + 1e-9


CLN = lambda t: re.sub(r'⟦([^|⟧]+)\|[^⟧]*⟧', r'\1', re.sub(r'\[\[\w+\|([^\]]+)\]\]', r'\1', t))


class PB:
    """One board. key: its name; sids: the slides it belongs to (the first gives the question); auto=0: opened by the button only."""

    def __init__(s, key, sids, rec=None, asks=None, ask=(), auto=1, h=None, story=None, q=None, rows=None, claims=None, opts=None, showopts=1):
        sids = [sids] if isinstance(sids, str) else sids
        r = REC.get(rec or re.sub(r's?(c\d)?$', '', sids[0]) if sids[0].startswith('x-') else sids[0], {})
        s.key, s.sids, s.auto = key, sids, auto
        s.h = h or r['t']
        s.story = [CLN(x[1] if isinstance(x, tuple) else x) for x in (story if story is not None else r.get('story', []))]
        s.claims = claims if claims is not None else r.get('claims')
        s.opts, s.a, s.showopts = opts or r.get('opts'), r.get('a'), showopts
        s.rows = rows or DTR.get(r.get('data') or '-')
        qa = [(l, CLN(t)) for l, t in r.get('asks', []) if not asks or l in asks]
        if q: s.q = [('', q)]
        elif qa: s.q = qa
        elif s.claims: s.q = [('', r.get('ask') or 'אילו מן הטענות נכונות?')]
        else: s.q = [('', s.story.pop())]
        s.steps, s.side, s.ans = [], [], ''
        PBS.append(s)
        BD[key] = s
        for i in sids: BK[i] = s
        if ask:
            s.step('קודם קוראים את השאלה: <b>מה מבקשים?</b>', ['Q'], 1)
            for i, (a, t) in enumerate(ask):
                y = 170 + i * 92
                s.w(840, y, a + ':', 23, RED)
                x = 840 - tw(a + ':', 23) - 22
                s.w(round(x), y, t, round(min(23, 23 * (x - 20) / tw(t, 23)), 1), BLU)

    # ---- steps and ink
    def step(s, t, u=(), tmp=0):
        s.steps.append(dict(t=t, s=[], h=[], u=list(u), tmp=tmp))
        return s

    def page(s, t, u=()):
        s.step(t, u)
        s.steps[-1]['pg'] = 1
        return s

    def _s(s, L): s.steps[-1]['s'].append(L); return s
    def _h(s, L): s.steps[-1]['h'].append(L); return s

    def p(s, x, y, t, z=17, w=600, c=NAVY, a='r'):
        return s._h(['t', x, y, t, z, w, c, a]) if s.steps[-1]['h'] else s._s(['p', x, y, t, z, w, c, a])

    def par(s, x, y, t, n, z=17, w=600, c=NAVY, lh=1.34):
        ln, k = '', 0
        for wd in t.split(' '):
            if ln and len(ln) + 1 + len(wd) > n: s.p(x, y + k * z * lh, ln, z, w, c); k += 1; ln = wd
            else: ln = (ln + ' ' + wd).strip()
        s.p(x, y + k * z * lh, ln, z, w, c)
        return y + k * z * lh

    def r(s, x, y, w, h, f='#fff', st='#c9cfdf', rx=10): return s._s(['r', x, y, w, h, f, st, rx])
    def w(s, x, y, t, z=20, c=BLU, a='r'): return s._h(['w', round(x, 1), round(y, 1), t, z, c, a])
    def hi(s, x, y, w, h, c='#ffd84d'): return s._h(['m', x, y, w, h, c])
    def circ(s, x, y, rx, ry, c=RED): return s._h(['c', round(x, 1), round(y, 1), round(rx, 1), round(ry, 1), c])
    def ln(s, x1, y1, x2, y2, c=BLU, w=3.2, dash=None): return s._h(['l', round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), c, w] + ([1] if dash else []))
    def yes(s, x, y, z=22): return s.w(x, y, '✓', z, GRN, 'c')
    def no(s, x, y, z=20): return s.w(x, y, '✗', z, RED, 'c')

    def arr(s, x1, y1, x2, y2, b=.2, c=RED, go=None):
        s._h(['a', round(x1), round(y1), round(x2), round(y2), b, c])
        return s._h(['g', round(x1), round(y1), round(x2), round(y2), b, c, go]) if go else s

    def cap(s, x, y, t, z=13, c=GREY, a='c'):
        for j, l in enumerate(t.split('|')): s.w(x, y + j * z * 1.7, l, z, c, a)
        return s

    def ringt(s, x, y, t, z, a='c', c=RED):
        q = tw(t, z)
        m = x if a == 'c' else x + q / 2 if a == 'l' else x - q / 2
        return s.circ(m + 1.5, y - z * .52, q / 2 * (1.24 if q > 90 else 1.04) + 17, z * .6 + 12, c)

    def dbl(s, x, y, t, z, c=RED):
        q = tw(t, z) / 2 + 7
        return s.ln(x - q, y, x + q, y, c, 2.2).ln(x - q, y + 4.5, x + q, y + 4.5, c, 2.2)

    def up(s, x, y, c=BLU, n=34): return s.arr(x, y + n / 2, x, y - n / 2, 0, c)
    def down(s, x, y, c=RED, n=34): return s.arr(x, y - n / 2, x, y + n / 2, 0, c)

    def dirn(s, x, y, d, z=18):
        """An arrow and a word: which way the ratio went. x = the centre."""
        t = {1: 'עולה', -1: 'יורד', 0: 'ללא שינוי'}[d]
        c = {1: BLU, -1: RED, 0: GREY}[d]
        if d: (s.up if d > 0 else s.down)(x - tw(t, z) / 2 - 20, y - z * .45, c)
        return s.w(x + (6 if d else 0), y, t, z, c, 'c')

    # ---- a fraction: numerator, line, denominator; captions above and below in small handwriting
    def frac(s, x, y, num, den, z=21, c=BLU, nl='', dl='', part='nbd', cz=13):
        w_ = max(tw(num, z), tw(den, z)) + 16
        if 'n' in part:
            s.w(x, y - 9, num, z, c, 'c')
            if nl: s.cap(x, y - 9 - z * 1.28 - 7, nl, cz)
        if 'b' in part: s.ln(x - w_ / 2, y, x + w_ / 2, y, NAVY, 2.8)
        if 'd' in part:
            s.w(x, y + 10 + z * 1.12, den, z, c, 'c')
            if dl: s.cap(x, y + 10 + z * 1.12 + cz * 1.75, dl, cz)
        return s

    def fe(s, x, y, num, den, res, z=19, c=BLU, rc=None, ring=False, a='c', part=0):
        """num over den = res, written left to right; x is its centre (or its left end, a='l'). part 1: the fraction only, part 2: only = res."""
        assert same(nev(num) / nev(den), res), (s.key, num, den, res)
        wf, wr, we = max(tw(num, z), tw(den, z)) + 16, tw(res, z + 1), tw('=', z)
        gp = 30 if ring else 12
        W_ = wf + 12 + we + gp + wr
        x0 = x - W_ / 2 if a == 'c' else x
        if part != 2: s.frac(x0 + wf / 2, y, num, den, z, c)
        s.xr = x0 + W_
        if part == 1: return s
        s.w(x0 + wf + 12 + we / 2, y + z * .5, '=', z, NAVY, 'c').w(x0 + W_ - wr / 2, y + z * .5, res, z + 1, rc or GRN, 'c')
        if ring: s.ringt(x0 + W_ - wr / 2, y + z * .5, res, z + 1)
        s.xr = x0 + W_
        return s

    def ratio(s, y, name, nw, dw, nv, dv, res, uN=(), uD=(), x=22, z=22, t=None, wz=16.5, page=None):
        """A formula, slowly: its name, the numerator in words, the denominator in words, then the figures under the words, and the result."""
        assert same(nev(nv) / nev(dv), res), (s.key, nv, dv, res)
        t = dict(t or {})
        nz = 19
        x1 = x + tw(name, nz) + 14
        wf = max(tw(nw, wz), tw(dw, wz)) + 16
        c1 = x1 + 24 + wf / 2
        x2 = c1 + wf / 2 + 12
        nf = max(tw(nv, z), tw(dv, z)) + 16
        c2 = x2 + 24 + nf / 2
        x3 = c2 + nf / 2 + 12
        cr = x3 + 40 + tw(res, z + 2) / 2
        say = lambda k, d: t.get(k, d)
        (s.page if page else s.step)(say('name', f'כותבים את הנוסחה, קודם במילים. מתחילים בשם: {name}.')).w(x, y + 9, name, nz, NAVY, 'l').w(x1 + 7, y + 9, '=', nz, NAVY, 'c')
        s.step(say('nw', f'למעלה, במונה: {nw}.')).w(c1, y - 9, nw, wz, NAVY, 'c')
        s.step(say('dw', f'קו שבר, ומתחתיו המכנה: {dw}.')).ln(c1 - wf / 2, y, c1 + wf / 2, y, NAVY, 2.8).w(c1, y + 10 + wz * 1.12, dw, wz, NAVY, 'c')
        s.step(say('nv', f'עכשיו מציבים מספרים. במונה: {nv}.'), uN).w(x2 + 7, y + 9, '=', nz, NAVY, 'c').w(c2, y - 9, nv, z, BLU, 'c')
        s.step(say('dv', f'במכנה: {dv}.'), uD).ln(c2 - nf / 2, y, c2 + nf / 2, y, NAVY, 2.8).w(c2, y + 10 + z * 1.12, dv, z, BLU, 'c')
        s.step(say('res', (f'{nv} = {f2(nev(nv))}. מחלקים: {f2(nev(nv))} חלקי {dv} שווה {res}.' if re.search(' [-+] ', nv) else f'מחלקים: {nv} חלקי {dv} שווה {res}.'))).w(x3 + 7, y + 9, '=', nz, NAVY, 'c').w(cr, y + 11, res, z + 2, GRN, 'c').ringt(cr, y + 11, res, z + 2)
        s.xr = cr + tw(res, z + 2) / 2 + 20
        return s

    # ---- printed tables that the pencil fills
    def table(s, x, y, w, title, rows, rh=32, z=16.5, cols=None):
        """rows: (key, label, kind). cols: the centres of the figure columns, with their heads: [(x, head)]. Returns the base line of each row."""
        n = len(rows)
        s.r(x, y, w, 34 + rh * n, '#fff', '#c9cfdf', 10).r(x, y, w, 34, NAVY, NAVY, 10).r(x, y + 20, w, 14, NAVY, NAVY, 0)
        s._s(['p', x + w - 14, y + 24, title, 17, 800, '#fff', 'r'])
        for cx, hd in cols or []: s._s(['p', cx, y + 24, hd, 16.5, 800, '#fff', 'c'])
        T = {}
        for i, (k, lab, kind) in enumerate(rows):
            yy = y + 34 + i * rh
            if kind: s.r(x + 1, yy, w - 2, rh, '#fff3cf' if kind == 'tot' else '#eef2ff', 'none', 0)
            elif i: s.r(x + 8, yy, w - 16, 1, '#e4e7ef', 'none', 0)
            s._s(['p', x + w - 14, yy + rh * .68, lab, z, 800 if kind else 600, NAVY, 'r'])
            T[k] = round(yy + rh * .5 + z * .42 + 3.5, 1)
        return T

    # ---- help cards, shown from the step at which they are written here
    def card(s, k, title, html):
        ic = dict(dfn='📖', say='🙋', rem='🔔', mix='⚠️', bak='🔁', tip='💡', **{'not': '🚫'})[k]
        s.side.append(dict(k=k, at=len(s.steps), t=f'{ic} {title}', b=html if html.startswith('<') else f'<p>{html}</p>'))
        return s

    def back(s, t, *go): return s.card('bak', 'איפה למדנו את זה', f'<p>{t}</p><p class="lk">' + ''.join(f'<button data-go="{g}">{l}</button>' for g, l in go) + '</p>')
    def end(s, ans): s.ans = ans; return s


# ================================================================ scenes that repeat
def BOX(b, x, y, w, h, c=NAVY):
    """A rectangle drawn by hand."""
    return b.ln(x, y, x + w, y, c, 3).ln(x + w, y, x + w, y + h, c, 3).ln(x + w, y + h, x, y + h, c, 3).ln(x, y + h, x, y, c, 3)


def AXIS(b, y, mx=2, st=.5, x0=70, x1=800, t='מציירים ציר, ומסמנים עליו את 1. בערך הזה הנכסים השוטפים שווים להתחייבויות השוטפות.'):
    """The number line of a ratio: 0 on the left, and 1 marked. Returns the place of a value."""
    X = lambda v: x0 + (x1 - x0) * v / mx
    b.step(t).ln(x0, y, x1 + 34, y, NAVY, 3).ln(x1 + 19, y - 9, x1 + 34, y, NAVY, 3).ln(x1 + 19, y + 9, x1 + 34, y, NAVY, 3)
    v = 0
    while v <= mx + 1e-9:
        one = abs(v - 1) < 1e-9
        b.ln(X(v), y - (12 if one else 7), X(v), y + (12 if one else 7), RED if one else NAVY, 4 if one else 2.6)
        b.w(X(v), y + (45 if one else 32), f'{v:g}', 21 if one else 14, RED if one else GREY, 'c')
        v += st
    return X


def POINT(b, x, y, t, c=GRN, up=1, z=20):
    """A value on the line: an arrow from its figure to its place."""
    return b.w(x, y - 52 if up else y + 78, t, z, c, 'c').arr(x, y - 44 if up else y + 54, x, y - 9 if up else y + 44, 0, c)


def SUMS(b, right, left, y=10, rh=None, t0='מציירים שתי עמודות. נמיין כל סעיף, אחד אחד.', uk=lambda lab, v: [lab]):
    """Two columns filled item after item with a running total. A side: (title, [(label, value, what is said[, 'out'])], the name of the total, total)."""
    b.step(t0)
    rh = rh or (36 if max(len(right[1]), len(left[1])) < 5 else 32)
    F = {}
    for sd, x in ((right, 450), (left, 12)):
        rows = [(i, '', '') for i in range(len(sd[1]))] + [('t', sd[2], 'tot')]
        F[x] = b.table(x, y, 418, sd[0], rows, rh)
        b._s(['p', x + 48, y + 24, 'עד כאן', 16, 700, '#e3edff', 'c'])
    for sd, x in ((right, 450), (left, 12)):
        run, vals = 0, []
        for i, it in enumerate(sd[1]):
            lab, v_, say = it[:3]
            yb = F[x][i]
            z_ = min(16.5, 16.5 * 205 / tw(lab, 16.5))
            b.step(say, uk(lab, v_))
            if len(it) > 3: b.w(x + 404, yb, lab, z_, GREY).w(x + 168, yb, f2(v_), 16.5, GREY, 'c').no(x + 108, yb + 1, 16)
            else:
                run += v_
                vals.append(f2(v_))
                b.w(x + 404, yb, lab, z_, NAVY).w(x + 168, yb, f2(v_), 16.5, NAVY, 'c').yes(x + 108, yb + 1, 16).w(x + 48, yb, f2(run), 15, GREY, 'c')
        assert run == sd[3], (b.key, sd[2], run)
        b.step(f'מחברים: {" + ".join(vals)} = {f2(run)}. זה {sd[2]}.' if len(vals) < 6 else f'הסכום המצטבר האחרון הוא {f2(run)}. זה {sd[2]}.').w(x + 168, F[x]['t'] - 1, f2(run), 18, BLU, 'c').dbl(x + 168, F[x]['t'] + 4, f2(run), 18)
    return b


def CHANGE(b, title, rows, u=(), y=10, rh=38, t0='קודם כותבים מה היה לפני הפעולה.', page=0, src=None):
    """What moves: before, the change, after. rows: (label, before, change, what is said, data keys[, printed name])."""
    (b.page if page else b.step)(t0, u)
    X = (505, 330, 130)
    T = b.table(12, y, 856, title, [(i, r[0], '') for i, r in enumerate(rows)], rh, 17, cols=[(X[0], 'לפני'), (X[1], 'השינוי'), (X[2], 'אחרי')])
    src = src or {}
    for i, r_ in enumerate(rows):
        if r_[0] not in src: b.w(X[0], T[i], f2(r_[1]), 17.5, NAVY, 'c')
    for i, r_ in enumerate(rows):
        if r_[0] in src: b.step(*src[r_[0]]).w(X[0], T[i], f2(r_[1]), 17.5, BLU, 'c').circ(X[0], T[i] - 8, tw(f2(r_[1]), 17.5) / 2 + 15, 16)
    for i, r_ in enumerate(rows):
        v0, d = r_[1], r_[2]
        b.step(r_[3], r_[4] if len(r_) > 4 else ())
        if d: b.w(X[1], T[i], f'+ {f2(d)}' if d > 0 else f'({f2(-d)})', 17.5, BLU if d > 0 else RED, 'c').arr(X[1] - 52, T[i] - 7, X[2] + 48, T[i] - 7, 0, GREY)
        else: b.w(X[1], T[i], 'ללא שינוי', 14.5, GREY, 'c')
        b.w(X[2], T[i], f2(v0 + d), 17.5, NAVY, 'c')
    return y + 34 + rh * len(rows)


def COMPARE(b, y, rows, h=112, heads=('לפני', 'אחרי'), z=18):
    """Ratios before and after, one under the other. rows: (name, num0, den0, res0, num1, den1, res1, dir, [said before, said after, said of the direction], keys)."""
    for i, (nm, n0, d0, r0, n1, d1, r1, dr, say) in enumerate(rows):
        yy = y + i * h + h * .5 + (14 if heads else 0)
        b.step(say[0])
        if not i and heads:
            for x_, t_ in ((590, heads[0]), (335, heads[1]), (96, 'הכיוון')): b._s(['p', x_, y + 6, t_, 17, 900, '#3552a8', 'c'])
        if i: b.r(14, y + i * h + (12 if heads else 0), 852, 1.4, '#d5dcec', 'none', 0)
        b.w(864, yy + 7, nm, min(18, 18 * 185 / tw(nm, 18)), NAVY)
        for q_, (x_, n_, d_, res_) in enumerate(((590, n0, d0, r0), (335, n1, d1, r1))):
            if q_: b.step(say[1])
            if ' - ' in n_ and '. ' not in say[q_] and f2(nev(n_)) + ' חלקי' in say[q_] and n_ not in say[q_]:   # the subtraction is said and written first
                v_ = f2(nev(n_))
                say = [*say]
                say[q_] = say[q_].replace(v_ + ' חלקי', f'{n_} = {v_}. {v_} חלקי', 1)
                b.steps[-1]['t'] = say[q_]
            if ' - ' in n_ and say[q_].count('. '):
                a_, z_ = say[q_].rsplit('. ', 1)
                b.steps[-1]['t'] = a_ + '.'
                b.fe(x_, yy, n_, d_, res_, z, rc=NAVY, part=1)
                b.step(z_ if not z_.startswith('חלקי') else f2(nev(n_)) + ' ' + z_).fe(x_, yy, n_, d_, res_, z, rc=NAVY, part=2)
            else: b.fe(x_, yy, n_, d_, res_, z, rc=NAVY)
        assert dr == (0 if r0 == r1 else 1 if nev(r1) > nev(r0) else -1), (b.key, nm)
        b.step(say[2]).dirn(100, yy + 7, dr)
    return b


def FOUR(b, y, rows, h=86, t0=None):
    """Four ratios without figures: what happened to the numerator and to the denominator, and the direction. States: 1, -1, 0."""
    X = (560, 380, 120)
    b.step(t0 or 'עכשיו שואלים על כל יחס: מה קרה למונה, ומה קרה למכנה?')
    T = b.table(12, y, 856, 'היחס', [(i, r[0], '') for i, r in enumerate(rows)], h, 18, cols=[(X[0], 'המונה'), (X[1], 'המכנה'), (X[2], 'הכיוון')])
    def st(x, yb, v_, nm):
        b.w(x, yb - 15, nm, min(14, 14 * 165 / tw(nm, 14)), GREY, 'c')
        if v_: (b.up if v_ > 0 else b.down)(x, yb + 11, BLU if v_ > 0 else RED, 24)
        else: b.w(x, yb + 16, 'ללא שינוי', 14, GREY, 'c')
    for i, (nm, nn, ns, dn, ds, dr, s1, s2) in enumerate(rows):
        b.step(s1)
        st(X[0], T[i], ns, nn), st(X[1], T[i], ds, dn)
        b.step(s2).dirn(X[2], T[i] + 4, dr, 19)
    return b


def LEGS(b, legs, y=52):
    """The two legs of an event: (label, +1 / -1, what it is, said)."""
    X = (650, 230)
    for i, (lab, d, kind, say, *u) in enumerate(legs):
        x = X[i]
        b.step(say, *u)
        b.r(x - 200, y - 44, 400, 84, '#f3f7ff' if d > 0 else '#fff4ef', '#b9c6e6' if d > 0 else '#efc7b8')
        nm_, am_ = lab.rsplit(': ', 1) if ': ' in lab else (lab, '')
        am_ = f'({am_[2:]})' if am_.startswith('- ') else am_
        z_ = min(20, 20 * 300 / tw(nm_ + ':  ' + am_, 20))
        wt_ = tw(nm_ + (':' if am_ else ''), z_)
        full_ = wt_ + (12 + tw(am_, z_) if am_ else 0)
        b.w(x + 22 + full_ / 2, y - 6, nm_ + (':' if am_ else ''), z_, NAVY)
        if am_: b.w(x + 22 + full_ / 2 - wt_ - 12, y - 6, am_, z_, BLU if d > 0 else RED)
        b.cap(x + 22, y + 24, kind, 15)
        (b.up if d > 0 else b.down)(x - 168, y - 2, BLU if d > 0 else RED, 46)
    return b


LROWS = [('s', 'מכירות', ''), ('c', 'עלות המכירות', ''), ('g', 'רווח גולמי', 'sub'), ('m', 'מכירה ושיווק', ''), ('a', 'הנהלה וכלליות', ''), ('o', 'רווח תפעולי', 'sub'), ('f', 'הוצאות מימון', ''),
         ('p', 'רווח לפני מס', 'sub'), ('t', 'מסים על ההכנסה', ''), ('n', 'רווח נקי', 'tot')]


def LADDER(b, d, u, margins='gon', merged=False, say=None, till=None):
    """The income statement, a line per click, and then the margins beside it. d: sales, cost, selling, general, finance, tax. merged: one line of operating expenses."""
    say = say or {}
    s_, c, m, a, f, t = d
    rows = [r for r in LROWS if not (merged and r[0] == 'a')]
    if merged: rows = [(k, 'הוצאות תפעוליות' if k == 'm' else l, kd) for k, l, kd in rows]
    if till: rows = rows[:[r[0] for r in rows].index(till) + 1]   # a question about the operating profit stops there
    b.step(say.get('0', 'מציירים את הסעיפים של דוח רווח והפסד, לפי הסדר. עדיין בלי מספרים.'))
    T = b.table(470, 8, 398, 'דוח רווח והפסד', rows, 43 if merged else 36, 17)
    X = 540
    put = lambda k, t_, c_=NAVY: b.w(X, T[k], t_, 17.5, c_, 'c')
    def sub(k, t_, txt, col=BLU):
        b.step(txt)
        put(k, t_.split(' = ')[1], col)
        b.w(456, T[k], t_, min(16, 16 * 238 / tw(t_, 16)), GREY)
        b.dbl(X, T[k] + 4, t_.split(' = ')[1], 17.5)
    b.step(say.get('s', f'השורה הראשונה: מכירות, {f2(s_)}.'), [u[0]]); put('s', f2(s_))
    b.step(say.get('c', f'מפחיתים את עלות המכירות, {f2(c)}. הוצאה נכתבת בסוגריים.'), [u[1]]); put('c', f'({f2(c)})')
    g = s_ - c
    sub('g', f'{f2(s_)} - {f2(c)} = {f2(g)}', say.get('g', 'התוצאה היא הרווח הגולמי.'))
    if merged:
        b.step(say.get('m', f'מפחיתים את ההוצאות התפעוליות, {f2(m + a)}.'), [u[2]]); put('m', f'({f2(m + a)})')
        o = g - m - a
        sub('o', f'{f2(g)} - {f2(m + a)} = {f2(o)}', say.get('o', 'הגענו לרווח התפעולי: הרווח מן העסק עצמו.'))
    else:
        b.step(say.get('m', f'הוצאות מכירה ושיווק: {f2(m)}.'), [u[2]]); put('m', f'({f2(m)})')
        b.step(say.get('a', f'הוצאות הנהלה וכלליות: {f2(a)}.'), [u[3]]); put('a', f'({f2(a)})')
        o = g - m - a
        sub('o', f'{f2(g)} - {f2(m)} - {f2(a)} = {f2(o)}', say.get('o', 'הגענו לרווח התפעולי: הרווח מן העסק עצמו, לפני מימון ומסים.'))
    n = o - f - t
    if not till:
        b.step(say.get('f', f'מפחיתים את הוצאות המימון, {f2(f)}.'), [u[-2]]); put('f', f'({f2(f)})')
        sub('p', f'{f2(o)} - {f2(f)} = {f2(o - f)}', say.get('p', 'התוצאה היא הרווח לפני מס.'))
        b.step(say.get('t', f'מפחיתים את המסים על ההכנסה, {f2(t)}.'), [u[-1]]); put('t', f'({f2(t)})')
        sub('n', f'{f2(o - f)} - {f2(t)} = {f2(n)}', say.get('n', 'השורה האחרונה בדוח: הרווח הנקי.'), GRN)
    nm = dict(g=('שיעור רווח גולמי', g, 'הרווח הגולמי'), o=('שיעור רווח תפעולי', o, 'הרווח התפעולי'), n=('שיעור רווח נקי', n, 'הרווח הנקי'))
    for j, k in enumerate(margins):
        lab, v_, full = nm[k]
        res = pc(v_ / s_)
        y = T[k] - (22 if merged and k == 'g' else 6 if k != 'n' else 16)
        b.step(say.get('r' + k, f'{full} חלקי המכירות: {f2(v_)} חלקי {f2(s_)} שווה {res}.' + (' המכנה הוא תמיד המכירות.' if not j else '')), [u[0]])
        b.fe(12, y, f2(v_), f2(s_), res, 17, ring=True, a='l')
        b.cap(16, y - 38, lab, 13.5, NAVY, 'l')
    return T


def EFFECT(b, items, wide=False):
    """Which margin moves when one line of the statement moves. items: (head, line key, +1 / -1 of the figure, (gross, operating, net), [said of the line, said of the margins], keys)."""
    b.step('כותבים את הסעיפים של דוח רווח והפסד, לפי הסדר. שלושת הרווחים מסומנים: רווח גולמי, רווח תפעולי ורווח נקי.')
    rows = [r for r in LROWS if r[0] != 'p']
    T = b.table(560, 8, 308, 'דוח רווח והפסד', rows, 42, 17.5)
    n = len(items)
    w_ = 520 / n
    X = [540 - w_ * (i + .5) for i in range(n)]
    b.r(16, 8, 528, 34, '#eef2ff', '#c9cfdf')
    for x, it in zip(X, items): b._s(['p', x, 31, it[0], 17 if n < 5 else 16, 900, NAVY, 'c'])
    for k in 'gon': b.r(16, T[k] - 27, 528, 41, '#f8faff', '#dfe6f5', 6)
    for x, (hd, k, sg, dr, say, *u) in zip(X, items):
        up_ = sg > 0
        q_ = len(dict((r[0], r[1]) for r in rows)[k]) * 17.5 * .53
        b.step(say[0], *u[:1])
        b.circ(854 - q_ / 2, T[k] - 7, q_ / 2 * 1.16 + 13, 18, RED)
        b.w(x + 14, T[k] + (1 if k != 's' else 4), 'גדל' if up_ else 'קטן', 16, BLU if up_ else RED, 'c')
        (b.up if up_ else b.down)(x - 26, T[k] - 6, BLU if up_ else RED, 26)
        above = [q for q, d_ in zip('gon', dr) if not d_]
        if above:
            b.step(say[1])
            for q in above: b.w(x, T[q], 'ללא שינוי', min(15, 15 * (w_ - 14) / tw('ללא שינוי', 15)), GREY, 'c')
        b.step(say[2] if above else say[1])
        if len(u) > 1: b.card(*u[1])
        for q, d_ in zip('gon', dr):
            if d_:
                b.w(x + 14, T[q], 'עולה' if d_ > 0 else 'יורד', 16, BLU if d_ > 0 else RED, 'c')
                (b.up if d_ > 0 else b.down)(x - 26, T[q] - 6, BLU if d_ > 0 else RED, 26)
    return T


def BAL(b, y, assets, lia, t0='מציירים את המאזן בשתי עמודות, כמו במחברת: הנכסים מימין, ההתחייבויות וההון העצמי משמאל.', rh=36, note='', calc=None):
    """The balance sheet in two columns, as in the course notebook: equity completes the left column to the total of the assets.
    assets: (total, said, keys). lia: [(label, value, said, keys, kind)], the last one is the equity and its value is the complement."""
    tot, sayA, kA = assets
    n = len(lia)
    b.step(t0)
    TA = b.table(450, y, 418, 'נכסים', [(i, '', '') for i in range(n)] + [('t', 'סך הנכסים', 'tot')], rh)
    TL = b.table(12, y, 418, 'התחייבויות והון עצמי', [(i, it[0], it[4] if len(it) > 4 else '') for i, it in enumerate(lia)] + [('t', 'סך ההתחייבויות וההון העצמי', 'tot')], rh)
    XA_, XL_ = 520, 74
    b.step(sayA, kA).w(XA_, TA['t'] - 1, f2(tot), 19, BLU, 'c')
    if note: b.w(659, y + 34 + rh * n / 2 + 6, note, 16, GREY, 'c')
    b.step(f'נכסים = התחייבויות והון עצמי. לכן גם העמודה השמאלית מסתכמת ב-{f2(tot)}.').w(XL_, TL['t'] - 1, f2(tot), 19, BLU, 'c')
    s_ = 0
    for i, it in enumerate(lia[:-1]):
        sub_ = len(it) > 4 and it[4] == 'sub'
        b.step(it[2], it[3]).w(XL_, TL[i], f2(it[1]), 18, RED, 'c')
        if sub_: b.dbl(XL_, TL[i] + 4, f2(it[1]), 18)
        s_ = it[1] if sub_ else s_ + it[1]
    e = lia[-1]
    assert e[1] == tot - s_, (b.key, e)
    yc = y + 34 + rh * (n + 1) + 34
    b.step(e[2], e[3]).w(860, yc, f'המשלים ל-{f2(tot)}:', 19, NAVY).w(640, yc, f'{f2(tot)} - {f2(s_)} = {f2(e[1])}', 20, GRN).w(XL_, TL[n - 1], f2(e[1]), 18, GRN, 'c').circ(XL_, TL[n - 1] - 7, tw(f2(e[1]), 18) / 2 + 16, 17, GRN)
    return yc


def TWOCO(b, y, heads, rows, rh=62, title='באלפי ש״ח', X=(400, 150), t0='מציירים טבלה: שורה לכל נתון, ועמודה לכל חברה.', z=18):
    """Two companies side by side in a table. rows: (key, label, kind). Returns the base line of each row."""
    b.step(t0)
    return b.table(12, y, 856, title, rows, rh, z, cols=[(X[0], heads[0]), (X[1], heads[1])]), X


def CLAIMS(b, items, pages=None, t0='כותבים את הטענות על הלוח. נבדוק אותן אחת אחת.', yes='נכונה', no='שגויה', lead='טענה'):
    """items: (claim, verdict, [(said, ink), ...], said with the verdict). ink: a function of the board and the top of the free space under the claim."""
    n = len(items)
    pages = pages or [n]
    k = 0
    for pg, m in enumerate(pages):
        H_ = 572 / m
        (b.page if pg else b.step)(t0 if not pg else 'ממשיכים לטענות הבאות.')
        Y = []
        for i in range(m):
            y = 4 + i * H_
            b.r(12, y, 856, H_ - 8, '#fff', '#d3daea', 10)
            b._s(['p', 854, y + 26, f'{lead} {k + i + 1}', 18, 900, '#3552a8', 'r'])
            Y.append(b_par(b, 854 - len(lead) * 10 - 30, y + 26, items[k + i][0], 80 if m > 3 else 74, 17.5 if m > 3 else 18.5))
        for i in range(m):
            t_, ok, ink, fin = items[k + i]
            y0, yb = Y[i], 4 + (i + 1) * H_ - 8
            for say, fn in ink:
                b.step(say, [f'טענה {k + i + 1}'])
                fn(b, y0, yb)
            b.step(fin, [f'טענה {k + i + 1}'])
            v_ = yes if ok else no
            b.w(66 + tw(v_, 19) / 2, yb - 16, v_, 19, GRN if ok else RED, 'c')
            (b.yes if ok else b.no)(34, yb - 14, 24)
        k += m
    return b


def b_par(b, x, y, t, n, z=16.5, lh=1.36):
    """A printed claim, wrapped. Returns the y under its last line."""
    ln, k = '', 0
    for wd in t.split(' '):
        if ln and len(ln) + 1 + len(wd) > n: b._s(['p', x, y + k * z * lh, ln, z, 650, NAVY, 'r']); k += 1; ln = wd
        else: ln = (ln + ' ' + wd).strip()
    b._s(['p', x, y + k * z * lh, ln, z, 650, NAVY, 'r'])
    return y + k * z * lh + 8


def BLOCK(b, x, y, w, h, lia, eq, tot, heads=True, zl=17, liab='התחייבויות', eqn='הון עצמי'):
    """The balance as two columns of the same height: assets on the right, liabilities and equity on the left. Returns the y of the border."""
    k = h * lia / tot
    b.r(x + w / 2 + 3, y, w / 2 - 3, h, '#eaf2ff', '#8fa9dc', 6)
    b.r(x, y, w / 2 - 3, k, '#ffe9e2', '#e3a18c', 6).r(x, y + k + 2, w / 2 - 3, h - k - 2, '#e3f4ea', '#8cc7a4', 6)
    if heads: b._s(['p', x + w * .75, y - 9, 'נכסים', 16, 900, NAVY, 'c']); b._s(['p', x + w * .25, y - 9, 'מי מימן', 16, 900, NAVY, 'c'])
    return y + k
