# Lesson 5: the scenes of the pencil boards of the statement of cash flows. Executed after pen.py.
PB.arc = lambda s, x1, y1, x2, y2, h, c=BLU, w=3: s._h(['q', round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), h, c, w])
nt = lambda x, y, t, z=17, c=BLU: (lambda b, y0, yb: b.w(x, y0 + y, t, z, c))
def arw_(x1, y1, x2, y2, c=GREY): return lambda b, y0, yb: b.arr(x1, y0 + y1, x2, y0 + y2, 0, c)
def two_(*f): return lambda b, y0, yb: [q(b, y0, yb) for q in f]


def tk_(s, ch, z, c):
    """A tick or a cross beside the last handwriting: after the result of a calculation, or at the end of a Hebrew line."""
    _, x, y, t, q, _, a = [e for e in s.steps[-1]['h'] if e[0] == 'w'][-1][:7]
    w = tw(t, q)
    l = x - w if a == 'r' else x - w / 2 if a == 'c' else x
    heb = re.search('[א-ת]', t) or l + w + 34 > 874
    return s.w(l - 22 if heb else l + w + 22, y + 1, ch, z, c, 'c')


PB.tk = lambda s, z=20: tk_(s, '✓', z, GRN)
PB.tx = lambda s, z=18: tk_(s, '✗', z, RED)


sg = lambda v: f'({f2(-v)})' if v < 0 else f2(v)
fit_ = lambda t, z, w: min(z, z * w / tw(t, z))
def ww(b, x, y, t, z, w, c=NAVY, a='r'): return b.w(x, y, t, round(fit_(t, z, w), 2), c, a)


def plus_minus(vals):
    """The sum of a column in two small sums: first everything that is added, then everything that is deducted."""
    A, M = [v for v in vals if v > 0], [-v for v in vals if v < 0]
    sa, sm = sum(A), sum(M)
    e1 = ' + '.join(f2(v) for v in A) + (f' = {f2(sa)}' if len(A) > 1 else '')
    e2 = f'{f2(sa)} - ' + ' - '.join(f2(v) for v in M) + f' = {sg(sa - sm)}' if M else ''
    return e1, e2, sa, sm


# ---- stages: the strip above the drawing. stage() opens one from the next step on; found() writes its result in the strip.
_step0 = PB.step
def _step5(s, t, u=(), tmp=0):
    _step0(s, t, u, tmp)
    if getattr(s, '_k', None) is not None: s.steps[-1]['k'], s._k = s._k, None
    return s


def stage_(s, name):
    if not hasattr(s, 'stg'): s.stg = []
    s.stg.append(name)
    s._k = s.k_ = len(s.stg) - 1
    return s


def found_(s, t):
    f = s.steps[-1].setdefault('f', {})
    f[s.k_] = (f[s.k_] + ', ' if s.k_ in f else '') + t
    return s


def stop_(s, t, u, x, y, z=24):
    """A stop before the sign or the figure is shown: a question, and a question mark in the empty place. It leaves with the next click."""
    s.step(t, u, 1)
    s.steps[-1]['q'] = 1
    return s.w(x, y, '?', z, RED, 'c').circ(x + 1, y - z * .45, 19, 19)


PB.step, PB.stage, PB.found, PB.stop = _step5, stage_, found_, stop_
val_ = lambda t: -nev(t[1:-1]) if re.fullmatch(r'\([\d,.]+\)', t) else nev(t)


def nm_(lab):
    """The name of a row, short enough to stand under its figure in a sum."""
    for a, r in ((r'^(?:ועוד|פחות): ', ''), (r'^הוצאות פחת$', 'הוצאות|פחת'), (r'^(נטרול) (רווח|הפסד) ההון$', r'\1|\2 ההון'), (r'^(עליית|ירידת) ערך (.+?)(?: להשקעה| למסחר)?$', r'\1 ערך|\2'),
                 (r'^(עלייה|ירידה) (ב.+)$', r'\1|\2'), (r'^תמורה ממכירת (.+?)(?: להשקעה)?$', r'תמורת|\1'), (r'^(רכישת|מכירת) (רכוש קבוע|נדל״ן|השקעות)(?: להשקעה| למסחר)?$', r'\1|\2'), (r'^(רכישת) (.+)$', r'\1|\2'),
                 (r'^(הנפקת) (.+)$', r'\1|\2'), (r'^פירעון הלוואות לזמן (קצר|ארוך)$', r'פירעון|לזמן \1'), (r'^(פירעון|סילוק) (.+)$', r'\1|\2'), (r'^(דיבידנד) (.+)$', r'\1|\2')):
        n = re.sub(a, r, lab)
        if n != lab and '|' in n: return n
        lab = n
    if len(lab) > 9 and ' ' in lab:
        i = min((m.start() for m in re.finditer(' ', lab)), key=lambda i: abs(i - len(lab) / 2))
        return lab[:i] + '|' + lab[i + 1:]
    return lab


def EQC(b, x, y, parts, z=19, a='c', cz=12.5, w=None, ms=430, cdy=0, op=12):
    """A calculation with the name of every number under it. parts: operators as text, and figures (text, name[, colour[, the place it flies from]])."""
    op_ = [op]
    e = ''.join(f' {p} ' if isinstance(p, str) else str(val_(p[0])) for p in parts)
    l, r = (eval(q) for q in e.replace('×', '*').split('='))
    assert abs(l - r) < 1e-6, (b.key, e)
    def lay(z, cz): return [tw(p, z) + 2 * op_[0] * z / 19 if isinstance(p, str) else max(tw(p[0], z), max(tw(c, cz) for c in p[1].split('|')) if p[1] else 0) for p in parts]
    two = [p if isinstance(p, str) else (p[0], (p[1] or '').replace('|', ' '), *p[2:]) for p in parts]
    one, parts = parts, two
    W_ = lay(z, cz)
    if w and sum(W_) > w: parts = one; W_ = lay(z, cz)
    if w and sum(W_) > w:
        while sum(W_) > w and op_[0] > 8: op_[0] -= .5; W_ = lay(z, cz)
        if sum(W_) > w: cz = max(11, cz * w / sum(W_)); W_ = lay(z, cz)
        while sum(W_) > w and z > 13: z -= .25; W_ = lay(z, cz)
        assert sum(W_) <= w + 6, (b.key, parts, sum(W_), w)
    x0 = x - sum(W_) if a == 'r' else x - sum(W_) / 2 if a == 'c' else x
    out = []
    for p, q in zip(parts, W_):
        c_ = x0 + q / 2
        x0 += q
        if isinstance(p, str): b.w(c_, y, p, z, NAVY, 'c'); continue
        t, n, c, src = (*p, None, None)[:4]
        if src: b._h(['g', round(src[0]), round(src[1] - 6), round(c_), round(y - z * .42), .12 if src[0] > c_ else -.12, c or BLU, t, ms])
        b.w(c_, y, t, z, c or NAVY, 'c')
        for j, q_ in enumerate(n.split('|') if n else ()): b.w(c_, y + 6 + cz + j * (cz + 4) + cdy, q_, round(cz, 1), GREY, 'c')
        out.append((c_, y))
    b.eqz, b.eqx = z, x0
    return out


def eq2(parts, z, cz, w, op=12):
    """Will the names under this calculation need two lines?"""
    return sum(tw(p, z) + 2 * op * z / 19 if isinstance(p, str) else max(tw(p[0], z), tw((p[1] or '').replace('|', ' '), cz)) for p in parts) > w


def LQ(b, y, lab, parts, z=19, x=860, lz=18, c=NAVY, w=None, cz=12, gap=16):
    """A calculation on a line of its own: what it finds, at the right, and then the figures with their names."""
    if lab: b.w(x, y, lab, lz, c)
    return EQC(b, x - (tw(lab, lz) + gap if lab else 0), y, parts, z, 'r', cz, w or x - (tw(lab, lz) + gap if lab else 0) - 10, 380)


def side_(b, f):
    """What f draws belongs to a side calculation: it is written before the rest of the step, and leaves with the next click."""
    st = b.steps[-1]
    kp, st['s'], st['h'] = (st['s'], st['h']), [], []
    f()
    st['sd'] = dict(s=st['s'], h=st['h'])
    st['s'], st['h'] = kp
    return b


def SIDE(b, y, parts, to=None, z=22, h=0):
    """A side calculation under the table: a light frame, every number with its name, and the result flies to its place. It leaves with the next click."""
    two = any('|' in p[1] for p in parts if not isinstance(p, str))
    h = 80 + (18 if two and eq2(parts, z, 13.5, 680) else 0)
    if y + h > 574: y = 574 - h
    def f():
        b.r(90, y, 700, h, '#fffaea', '#ecd9a0', 12)
        c = EQC(b, 440, y + 39, parts, z, 'c', 13.5, 680)
        if to: b._h(['g', round(c[-1][0]), round(y + 30), round(to[0]), round(to[1] - 6), .15, GREY, parts[-1][0], 520])
    return side_(b, f)


def pick_(q):
    """A stop that asks which of two figures: the data must not be marked before the answer."""
    return bool(q) and (len(re.findall(r'\d[\d,]+', q)) > 1 or 'שני מספרים' in q)


STOPS = {
 'wfo': {'הוצאות פחת': 'רגע לפני הסימן: ההוצאה הקטינה את הרווח, ומן הקופה לא יצא דבר. ההתאמה לרווח היא בפלוס או במינוס?', 'עליית ערך נדל״ן': 'ועכשיו להפך: הרווח גדל, ולקופה לא נכנס דבר. מה הסימן?'},
 'wfi': {'מכירת רכב המשלוחים': 'איזה סכום נכנס לטבלה: 35,000 שרשומים בספרים, או 40,000 שהקונה שילם?'},
 'wfs': {'sale': 'התמורה 36,000, והערך בספרים 30,000. רווח או הפסד? ובכמה?', 'neutral': 'רווח ההון כבר נספר בתוך הרווח הנקי. מה הסימן של הנטרול?', 'invest': 'וכמה נרשם בהשקעה: 80,000, 30,000, 6,000 או 36,000?'},
 'wff': {'דיבידנד ששולם': 'שני מספרים, 30,000 ו-12,000. איזה מהם יצא מן הקופה השנה?'},
 'yuval': {'עליית ערך נדל״ן להשקעה': 'עוצרים לרגע: הערך עלה. ההתאמה לרווח היא בפלוס או במינוס?'},
 'netef': {'ירידת ערך נדל״ן להשקעה': 'הערך ירד. ההתאמה לרווח היא בפלוס או במינוס?'},
 'irit': {'עלייה בלקוחות': 'הלקוחות חייבים לנו יותר. הכסף אצלנו או אצלם? ומה הסימן?'},
 'adit': {'ירידה בחייבים': 'היתרה של החייבים ירדה. האם גם הסימן במינוס?', 'ירידה בזכאים': 'גם היתרה של הזכאים ירדה. האם הסימן זהה לסימן של החייבים?'},
 'emek': {'ירידה במלאי': 'המלאי ירד. האם גם הסימן במינוס? חושבים רגע לפני שממשיכים.'},
 'tzeelon': {'עלייה בחייבים': 'החייבים עלו. נכס או התחייבות, ומה הסימן?', 'עלייה בספקים': 'גם הספקים עלו. האם הסימן זהה לסימן של החייבים?'},
 'shaked': {'הוצאות פחת': 'החברה הפסידה. האם הפחת עדיין בפלוס?'},
 'bal': {'הוצאות מראש': 'היתרה עלתה. האם נכנס כסף או יצא?', 'ספקים': 'גם כאן היתרה עלתה. האם גם הפעם במינוס?'},
 'b1': {'הוצאות לשלם': 'ההוצאות לשלם עלו. נכס או התחייבות, ומה הסימן?'},
 'ester': {'ירידה בלקוחות': 'לאיזה טור, ובאיזה סימן?', 'רכישת השקעות למסחר': 'השקעות למסחר. לאיזה טור?'},
 'yyerak': {'sale': 'לפני שמחשבים: הקונה שילם יותר מן הערך בספרים, או פחות?', 'neutral': 'הרווח הזה כבר בתוך הרווח הנקי. מה הסימן של הנטרול?', 'invest': 'ארבעה מספרים: 150,000, 60,000, 40,000 ו-100,000. איזה מהם נרשם בהשקעה?'},
 'bolognese': {'neutral': 'החברה הפסידה, אבל על המטחנה היה רווח הון. מה הסימן של הנטרול?', 'ירידה בחייבים': 'החייבים ירדו. ההתאמה לרווח היא בפלוס או במינוס?'},
 'yaara': {'sale': 'רווח או הפסד? משווים את התמורה לערך בספרים.', 'neutral': 'הפסד הון. האם גם אותו מנטרלים במינוס?'},
 'argaman': {'neutral': 'מה הסימן של הנטרול?'},
 'fin': {'דיבידנד ששולם': 'הוכרזו 100,000 ושולמו 40,000. איזה מספר נכתוב?'},
 'lul': {'הלוואות לזמן קצר': 'הלוואה לזמן קצר. שוטפת או מימון? ומה הסימן?'},
 'mapal': {'נטרול רווח ההון': 'רווח הון. מה סימן ההתאמה לרווח?', 'ירידה בחייבים': 'החייבים ירדו. מה הסימן?'},
 'livne': {'ספקים': 'היתרה עלתה. מה הסימן?', 'הוצאות לשלם': 'היתרה ירדה. נכס או התחייבות, ומה הסימן?'},
 'hadar': {'נטרול הפסד ההון': 'הפעם הפסד הון. מה הסימן?', 'ירידה בספקים': 'הספקים ירדו. מה הסימן?', 'דיבידנד ששולם': '52,000 או 36,000? ובאיזה טור?'},
 'shahar': {'invest': 'איזה מספר נרשם בהשקעה?', 'ירידה במלאי': 'המלאי ירד. לאיזה טור, ובאיזה סימן?'},
 'v2': {'עליית ערך השקעות': 'הערך עלה. מה הסימן?'}, 'v3': {'ירידה בזכאים': 'הזכאים ירדו. מה הסימן?'},
 'v4': {'רכישת בניין להשכרה': 'בניין להשכרה. האם הוא שייך להשקעה, ובאיזה סימן?'}, 'v5': {'sale': 'רווח או הפסד?', 'neutral': 'מה הסימן של הנטרול?'},
 'v6': {'הנפקת מניות': 'שני מספרים: הערך הנקוב והתמורה. איזה מהם נרשם?'}, 'v10': {'ירידה בלקוחות': 'הלקוחות ירדו, ושנה של הפסד. מה הסימן?'},
}   # the rows at which the lesson stops and asks for the sign: board -> {label: question}
WHY = {'הוצאה שלא במזומן': 'הוצאה שלא יצא בה כסף: ', 'הפסד שלא במזומן': 'הפסד שלא יצא בו כסף: ', 'הכנסה שלא במזומן': 'הכנסה שלא נכנס בה כסף: ', 'רווח שלא במזומן': 'רווח שלא נכנס בו כסף: ', 'כסף יצא': 'כסף יצא, ולכן ',
       'כסף נכנס': 'כסף נכנס, ולכן ', 'כסף יצא לנכס': 'כסף יצא, ולכן ', 'נכס עלה': 'נכס שעלה: ההתאמה ', 'נכס ירד': 'נכס שירד: ההתאמה ', 'התחייבות עלתה': 'התחייבות שעלתה: ההתאמה ',
       'התחייבות ירדה': 'התחייבות שירדה: ההתאמה ', 'הוחזר למלווים': 'כסף הוחזר למלווים: ', 'כסף מן הבנק': 'כסף נכנס מן הבנק: ', 'כסף מן הבעלים': 'כסף נכנס מן הבעלים: ', 'כסף מן המשקיעים': 'כסף נכנס מן המשקיעים: ',
       'כבר כלול בתמורה': 'הוא כבר בתוך הרווח הנקי, וגם בתוך התמורה שבהשקעה: ', 'נקודת המוצא': '', 'כל התמורה': 'כסף נכנס, כל התמורה: ', 'רק מה ששולם': 'כסף יצא אל הבעלים: ', 'התמורה, לא הנקוב': 'כסף נכנס מן הבעלים: '}


def full_(t, why):
    """A sign alone ('במינוס.') says too little: the reason of the row is said before it."""
    w = WHY.get(why, '')
    if not w: return t
    m = re.fullmatch(r'(?:(שוטפת|השקעה|מימון), )?(?:הפוך: |אותו כיוון: |נכס, הפוך לכיוון: )?(במינוס|בפלוס|מוסיפים|מפחיתים)\.', t)
    return t if not m else (f'{m[1]}. ' if m[1] else '') + w + m[2] + '.'


NC = ('הוצאה שלא במזומן', 'הפסד שלא במזומן')   # items that lowered the profit without cash: an adjustment upwards, never a cash inflow
ADJ = ' זו התאמה חיובית לרווח, ולא כסף שנכנס.'


def aj(v, on):
    """An adjustment to the profit carries its plus sign; the profit itself and real cash do not."""
    return f'+{f2(v)}' if on and v > 0 else sg(v)


def CF(b, title, rows, tot, total, y=8, rh=None, page=0, t0=None, one=0, cue='למה?', u0=(), pics=None, col=None, last='הסכום המצטבר האחרון הוא התשובה: {t}.'):
    """A column of the statement, written line after line with a running total.
    rows: (label, value or None, cue, what is said of the event, what is said of the sign, keys). None: the figure does not belong here."""
    n = len(rows)
    op = 'שוטפת' in tot   # the operating activity: the profit, and then only adjustments to it
    rh = rh or min(48, max(33, 400 / (n + 1)))
    (b.page if page else b.step)(t0 or ('פותחים טבלה. בשורה הראשונה הרווח, וכל שורה אחריה היא התאמה לרווח. רק השורה האחרונה היא התזרים.' if op else 'פותחים טבלה. שורה לכל נתון, ובסוף הסכום.'), u0)
    T = b.table(12, y, 856, title, [(i, '', '') for i in range(n)] + [('t', tot, 'tot')], rh, 17, cols=[(445, cue), (252, col or ('רווח והתאמות' if op else 'הסכום')), (88, 'עד כאן')])
    run = 0
    for i, (lab, v, why, s1, s2, *k) in enumerate(rows):
        k = k[0] if k else ()
        if v == '=':   # a sum on the way: the only line of its part that is a cash flow
            b.step(s1).w(854, T[i], lab, 17.5, GRN).w(252, T[i], sg(run), 19, GRN, 'c').ln(200, T[i] + 7, 304, T[i] + 7, GRN, 2.6)
            continue
        q_ = STOPS.get(b.key, {}).get(lab)
        b.step(s1, () if pick_(q_) else k)
        ww(b, 854, T[i], lab, 17, 286 if not pics else 208, NAVY if v is not None else GREY)
        if pics and pics[i]: PIC(b, 594, T[i] - 5, rh - 12, pics[i], NAVY if v is not None else GREY, 78)
        if v is None:
            if not one: ww(b, 445, T[i], why, 15, 205, GREY, 'c'); b.step(s2)
            else: ww(b, 445, T[i], why, 15, 205, GREY, 'c')
            NOADJ(b, 190, T[i], 15.5) if op else b.w(252, T[i], 'לא נכלל', 15, GREY, 'c').no(190, T[i] + 1, 16)
            continue
        was, run = run, run + v
        if why and not q_: ww(b, 445, T[i], why, 15, 205, GREY, 'c')
        if q_: b.stop(q_, () if pick_(q_) else k, 252, T[i] + 2)
        if q_ or s2 and not one: b.step(full_(s2, why) + (ADJ if op and v > 0 and why in NC else ''), k if q_ else ())
        if why and q_: ww(b, 445, T[i], why, 15, 205, GREY, 'c')   # the reason is the answer: it is written after the stop
        b.w(252, T[i], aj(v, i and (op or 'התאמה' in why)), 18, BLU if v > 0 else RED, 'c')
        if i and was:
            o_, a_ = ('+', f2(v)) if v > 0 else ('-', f2(-v))
            wd = 'ועוד' if v > 0 else 'פחות'
            b.step(f'עד כאן: ' + (f'{f2(was)} {o_} {a_} = {sg(run)}.' if was > 0 else f'{sg(was)} {wd} {a_} הם {sg(run)}.'))
            SIDE(b, y + 34 + rh * (n + 1) + 22, [(sg(was), 'עד השורה הקודמת', GREY, (88, T[last_])), o_, (a_, lab, BLU if v > 0 else RED, (252, T[i])), '=', (sg(run), 'עד כאן, כולל השורה הזו', NAVY)], (88, T[i]))
        b.w(88, T[i], sg(run), 15.5, GREY, 'c')
        last_ = i
    assert run == total, (b.key, title, run)
    b.step(last.format(t=sg(run)))._h(['g', 88, round(T[last_] - 6), 252, round(T['t'] - 7), .2, GRN if run > 0 else RED, sg(run), 620])
    b.w(252, T['t'], sg(run), 19, GRN if run > 0 else RED, 'c').dbl(252, T['t'] + 4.5, sg(run), 19)
    b.T = [(252, T[i]) for i in range(n)]
    return y + 34 + rh * (n + 1)


def COLS(b, title, heads, rows, totals, y=8, rh=None, page=0, t0=None, sumz=16):
    """Two or three columns: each figure goes to its own activity. rows: (label, column or None, value, cue, said of the event, said of the place and the sign, keys)."""
    n, m = len(rows), len(heads)
    X = (262, 96) if m == 2 else (366, 226, 86)
    cx, cw, lw = (460, 190, 280) if m == 2 else (512, 148, 254)
    ln_ = []   # the sums under the table, planned before it: how high is each
    for c, hd in enumerate(heads):
        A, M = [(r[2], nm_(r[0])) for r in rows if r[1] == c and r[2] > 0], [(-r[2], nm_(r[0])) for r in rows if r[1] == c and r[2] < 0]
        if len(A) + len(M) < 2: continue
        k_ = lambda L: [x for q in L for x in ('+', (f2(q[0]), q[1]))]
        W_ = 838 - tw(hd + ':', sumz)
        if len(A) > 1: ln_.append(62 if eq2(k_(A) + [('000,000', 'ההתאמות החיוביות')], 19, 12.5, W_) else 48)
        if len(A) < 2 or M: ln_.append(62 if eq2(k_(A[:1] if len(A) < 2 else [(1000000, 'ההתאמות החיוביות')]) + k_(M) + [('(000,000)', 'סך הכול ' + hd)], 19, 12.5, W_) else 48)
    rh = min(rh or 48, (572 - y - 34 - sum(ln_)) / (n + 1))
    (b.page if page else b.step)(t0 or 'פותחים טבלה עם טור לכל פעילות. כל נתון ייכנס לטור אחד.')
    T = b.table(12, y, 856, title, [(i, '', '') for i in range(n)] + [('t', 'סך הכול', 'tot')], rh, 17, cols=[(cx, 'למה?')] + list(zip(X, ['רווח והתאמות' if h_ == 'שוטפת' else h_ for h_ in heads])))
    C = [[] for _ in heads]
    for i, (lab, c, v, why, s1, s2, *k) in enumerate(rows):
        q_ = STOPS.get(b.key, {}).get(lab)
        b.step(s1, k[0] if k and not pick_(q_) else ())
        ww(b, 854, T[i], lab, 17, lw, NAVY if c is not None else GREY)
        ad = c is not None and heads[c] == 'שוטפת' and 'נקי' not in lab   # an adjustment to the profit
        wy = f'התאמה: {why}' if ad and why else why
        if why and not q_: ww(b, cx, T[i], wy, 14.5, cw, GREY, 'c')
        if c is None: b.step(s2).w(sum(X[:2]) / 2, T[i], 'לא בתזרים', 15, GREY, 'c').no(X[1] - 22, T[i] + 1, 16); continue
        if q_: b.stop(q_, k[0] if k and not pick_(q_) else (), sum(X[:2]) / 2, T[i] + 2)
        if s2 or q_: b.step(full_(s2, why) + (ADJ if ad and v > 0 and why in NC else ''), k[0] if k and q_ else ())
        if why and q_: ww(b, cx, T[i], wy, 14.5, cw, GREY, 'c')
        b.w(X[c], T[i], aj(v, ad), 17.5, BLU if v > 0 else RED, 'c')
        C[c].append((v, lab, T[i]))
    yy = y + 34 + rh * (n + 1) + 30
    ln_ = iter(ln_)
    COL_ = {'שוטפת': 'טור הרווח וההתאמות, לשם חישוב התזרים מפעילות שוטפת', 'השקעה': 'טור פעילות ההשקעה', 'מימון': 'טור פעילות המימון'}
    for c, hd in enumerate(heads):
        A, M = [q for q in C[c] if q[0] > 0], [q for q in C[c] if q[0] < 0]
        sa, sm = sum(v for v, *_ in A), -sum(v for v, *_ in M)
        assert sa - sm == totals[c], (b.key, hd, sa - sm)
        f_, tc = sg(totals[c]), GRN if totals[c] > 0 else RED
        def put(at=None):
            if at: b._h(['g', round(at[0]), round(at[1] - 8), X[c], round(T['t'] - 7), .2, tc, f_, 560])
            b.w(X[c], T['t'], f_, 18, tc, 'c').dbl(X[c], T['t'] + 4.5, f_, 18)
        if len(C[c]) == 1: b.step(f'ב{COL_[hd]} יש סכום אחד בלבד: {f_}. הוא גם הסכום של הטור.'); put((X[c], C[c][0][2])); continue
        nm = f'{hd}:'
        def line(parts, last=0):
            b.w(860, yy, nm, sumz, NAVY) if not line.d else b.w(860, yy, 'ומהן:', sumz, GREY)
            q = EQC(b, 852 - tw(nm if not line.d else 'ומהן:', sumz), yy, parts, 19, 'r', 12.5, 838 - tw(nm, sumz), 330)
            line.d = 1
            if last: put(q[-1])
        line.d = 0
        tm = lambda q, col, first=0: ((f2(-q[0]) if not first else sg(q[0])) if q[0] < 0 else f2(q[0]), nm_(q[1]), col, (X[c], q[2]))
        jn = lambda L, op, col: [x for i, q in enumerate(L) for x in (([op] if i else []) + [tm(q, col)])]
        e1 = ' + '.join(f2(q[0]) for q in A) + (f' = {f2(sa)}' if len(A) > 1 else '')
        e2 = f'{f2(sa)} - ' + ' - '.join(f2(-q[0]) for q in M) + f' = {f_}'
        tot_ = (f_, 'סך הכול|' + hd, tc)
        if not M: b.step(f'סוכמים את {COL_[hd]}: {e1}.'); line(jn(A, '+', BLU) + ['=', tot_], 1)
        elif not A: b.step(f'ב{COL_[hd]} כל השורות במינוס. -' + ' - '.join(f2(-q[0]) for q in M) + f' = {f_}.'); line([tm(M[0], RED, 1)] + [x for q in M[1:] for x in ('-', tm(q, RED))] + ['=', tot_], 1)
        elif len(A) == 1: b.step(f'סוכמים את {COL_[hd]}: {e2}.'); line([tm(A[0], BLU)] + [x for q in M for x in ('-', tm(q, RED))] + ['=', tot_], 1)
        else:
            pr_ = any('רווח נקי' in q[1] for q in A)   # the net profit is not an addition: the sum is named after what is in it
            sy_, nl_ = (('את הרווח הנקי ואת ההתאמות החיוביות', 'רווח והתאמות|חיוביות') if pr_ else ('את ההתאמות החיוביות', 'ההתאמות|החיוביות')) if hd == 'שוטפת' else ('את כל הכסף שנכנס', 'כל מה|שנכנס')
            b.step(f'סוכמים את {COL_[hd]}. קודם {sy_}: {e1}.'); line(jn(A, '+', BLU) + ['=', (f2(sa), nl_, NAVY)])
            yy += next(ln_)
            b.step(f'ומהן מפחיתים את כל מה שבסוגריים: {e2}.'); line([(f2(sa), nl_, NAVY)] + [x for q in M for x in ('-', tm(q, RED))] + ['=', tot_], 1)
        yy += next(ln_)
    return yy


def TWO(b, rows, y=8, rh=None, t0=None, page=0, heads=('ברווח', 'בקופה', 'ההתאמה לרווח'), profit=None, pk=()):
    """An event in the profit and in the till, and the adjustment between them. rows: (label, small words, profit, cash, [said of the profit, of the cash, of the adjustment], keys)."""
    (b.page if page else b.step)(t0 or 'על כל אירוע נשאל שתי שאלות: מה הוא עשה לרווח, ומה הוא עשה לקופה.')
    X = (470, 290, 100)
    n_ = len(rows) + (2 if profit else 0)
    rh = rh or min(92, 400 / n_)
    T = b.table(12, y, 856, 'האירוע', ([('n', '', '')] if profit else []) + [(i, '', '') for i in range(len(rows))] + ([('t', 'תזרים מפעילות שוטפת', 'tot')] if profit else []), rh, 18, cols=list(zip(X, heads)))
    if profit: b.step(f'השורה הראשונה היא תמיד הרווח הנקי: {f2(profit)}.', pk).w(854, T['n'], 'רווח נקי', 18, NAVY).w(X[2], T['n'], f2(profit), 20, NAVY, 'c')
    for i, (lab, sm, p_, c_, say, *k) in enumerate(rows):
        t = T[i]
        b.step(say[0], k[0] if k else ())
        ww(b, 854, t - (12 if sm else 0), lab, 18, 300)
        if sm and len(say) < 4: ww(b, 854, t + 15, sm, 14.5, 300, GREY)
        b.w(X[0], t, sg(p_), 20, BLU if p_ > 0 else RED if p_ < 0 else GREY, 'c')
        b.step(say[1]).w(X[1], t, sg(c_), 20, BLU if c_ > 0 else RED if c_ < 0 else GREY, 'c')
        a_ = c_ - p_
        if len(say) > 3:
            b.step(say[2])
            m_ = re.search(r'([\d,]+) - ([\d,]+) = ([\d,]+)', say[2])
            if m_ and len(k) > 1: SIDE(b, y + 34 + rh * n_ + 16, [(m_[1], k[1][0], NAVY), '-', (m_[2], k[1][1], NAVY), '=', (m_[3], k[1][2], RED)])
            ww(b, 854, t + 15, sm, 14.5, 300, RED)
        b.step(say[-1])
        b.arr(X[0] - tw(sg(p_), 20) / 2 - 12, t - 8, X[1] + tw(sg(c_), 20) / 2 + 16, t - 8, .3, AMB).w(X[2], t, aj(a_, 1), 21, GRN if a_ > 0 else RED, 'c').ringt(X[2], t, aj(a_, 1), 21)
    if profit:
        A_ = [(r[3] - r[2], r[0], T[i]) for i, r in enumerate(rows)]
        run = profit + sum(v for v, *_ in A_)
        b.step('סוכמים את הטור, מן הרווח הנקי ומטה: ' + f2(profit) + ''.join(f' {"+" if v > 0 else "-"} {f2(abs(v))}' for v, *_ in A_) + f' = {f2(run)}.')
        SIDE(b, y + 34 + rh * n_ + 16, [(f2(profit), 'רווח נקי', NAVY, (X[2], T['n']))] + [q for v, l_, t_ in A_ for q in ('+' if v > 0 else '-', (f2(abs(v)), l_, BLU if v > 0 else RED, (X[2], t_)))] + ['=', (f2(run), 'תזרים מפעילות|שוטפת', GRN)], (X[2], T['t']), 19)
        b.w(X[2], T['t'], f2(run), 20, GRN, 'c').dbl(X[2], T['t'] + 4.5, f2(run), 20)
    return y + 34 + rh * n_


def BAL(b, rows, profit, dep=None, tot=None, y=8, rh=40, page=0, t0=None, cards=None, pk=(), dk=()):
    """The operating activity from two balances: the net profit in the first row, a row for every adjustment to it, and the cash flow in the last row.
    rows: (label, at the start, at the end, asset?, what happened, keys)."""
    n = len(rows)
    (b.page if page else b.step)(t0 or 'פותחים טבלה אחת. השורה הראשונה היא הרווח הנקי, אחריה שורה לכל התאמה, ובשורה האחרונה התזרים מפעילות שוטפת.')
    X = (606, 502, 392, 250, 84)
    T = b.table(12, y, 856, 'הסעיף', [('n', '', '')] + ([('p', '', '')] if dep else []) + [(i, '', '') for i in range(n)] + [('t', 'תזרים מפעילות שוטפת', 'tot')], rh, 16.5,
                cols=list(zip(X, ('תחילת השנה', 'סוף השנה', 'השינוי', 'רווח והתאמות', 'עד כאן'))))
    yb, run, at = y + 34 + rh * (n + 2 + bool(dep)) + 22, profit, T['n']
    b.step(f'מתחילים מן הרווח הנקי: {f2(profit)}.', pk).w(854, T['n'], 'רווח נקי', 16.5, NAVY).w(X[3], T['n'], f2(profit), 18, NAVY, 'c').w(X[4], T['n'], f2(profit), 15.5, GREY, 'c')

    def upto(v, lab, t):
        nonlocal run, at
        was, run = run, run + v
        o_ = '+' if v > 0 else '-'
        b.step(f'עד כאן: {f2(was)} {o_} {f2(abs(v))} = {f2(run)}.')
        SIDE(b, yb, [(f2(was), 'עד השורה הקודמת', GREY, (X[4], at)), o_, (f2(abs(v)), lab, BLU if v > 0 else RED, (X[3], t)), '=', (f2(run), 'עד כאן, כולל השורה הזו', NAVY)], (X[4], t))
        b.w(X[4], t, f2(run), 15.5, GREY, 'c')
        at = t
    if dep:
        b.step(f'הוסף: הוצאות פחת, {f2(dep)}. הן הקטינו את הרווח, ולא יצא בגינן כסף: התאמה חיובית לרווח.', dk).w(854, T['p'], 'הוצאות פחת', 16.5, NAVY).w(X[3], T['p'], '+' + f2(dep), 18, BLU, 'c')
        upto(dep, 'הוצאות פחת', T['p'])
    out = []
    for i, (lab, o, e, a, say, *k) in enumerate(rows):
        t, d = T[i], e - o
        v = -d if a else d
        out.append(v)
        b.step(f'{lab}: בתחילת השנה {f2(o)}, ובסוף השנה {f2(e)}. מעתיקים.', k[0] if k else ())
        if i in (cards or {}): b.card(*cards[i])
        ww(b, 854, t, lab, 16.5, 190); b.w(X[0], t, f2(o), 17, NAVY, 'c').w(X[1], t, f2(e), 17, NAVY, 'c')
        b.step(f'השינוי הוא תמיד סוף השנה פחות תחילת השנה: {f2(e)} - {f2(o)} = {sg(d)}. היתרה {"עלתה" if d > 0 else "ירדה"}.')
        SIDE(b, yb, [(f2(e), 'סוף השנה', NAVY, (X[1], t)), '-', (f2(o), 'תחילת השנה', NAVY, (X[0], t)), '=', (sg(d), 'השינוי ביתרה', BLU if d > 0 else RED)], (X[2], t))
        b.w(X[2], t, sg(d), 17, NAVY, 'c')
        (b.up if d > 0 else b.down)(X[2] + 52, t - 7, BLU if d > 0 else RED, 20)
        q_ = STOPS.get(b.key, {}).get(lab)
        if q_: b.stop(q_, (), X[3], t + 2)
        b.step(('הוסף: ' if v > 0 else 'נכה: ') + say + (' נכס: סימן ההתאמה הפוך לכיוון השינוי.' if a else ' התחייבות: סימן ההתאמה באותו כיוון.')).arr(X[2] - tw(sg(d), 17) / 2 - 10, t - 7, X[3] + tw(aj(v, 1), 18) / 2 + 14, t - 7, 0, GREY).w(X[3], t, aj(v, 1), 18, BLU if v > 0 else RED, 'c')
        upto(v, lab, t)
    assert tot is None or run == tot, (b.key, run, tot)
    b.step(f'הסכום המצטבר האחרון הוא התזרים מפעילות שוטפת: {f2(run)}.')._h(['g', X[4], round(at - 6), X[3], round(T['t'] - 7), .2, GRN, f2(run), 560])
    b.w(X[3], T['t'], f2(run), 19, GRN, 'c').dbl(X[3], T['t'] + 4.5, f2(run), 19)
    b.v, b.T = out, {r[0]: (X[3], T[i]) for i, r in enumerate(rows)}
    return yb - 22


def ROLL(b, title, rows, name, full=1, right=1, y=8, page=0, t0=None, rh=40, check=1, said=None, w=418, close='בסוף השנה'):
    """The known table of an account: balance at the start, additions, deductions, balance at the end. The missing row is marked and then found.
    rows: (printed label, value or None, +1 / -1, said, keys); the last row is the balance at the end. name: the missing item, in full."""
    said = said or {}
    x = 450 if right else 12
    if w > 420: x = 868 - w
    (b.page if page == 1 else b.step)(t0 or 'מציירים את הטבלה המוכרת של חשבון: יתרה בתחילת השנה, מה שנוסף, מה שנגרע, יתרה בסוף השנה.')
    T = b.table(x, y, w, title, [(i, r[0], 'tot' if i == len(rows) - 1 else '') for i, r in enumerate(rows)], rh, 16.5)
    cx = x + 74
    unk = [i for i, r in enumerate(rows) if r[1] is None][0]
    for i, r in enumerate(rows):
        if i == unk: continue
        b.step(r[3], r[4] if len(r) > 4 else ()).w(cx, T[i], f'({f2(r[1])})' if r[2] < 0 and i < len(rows) - 1 else f2(r[1]), 18, NAVY if i in (0, len(rows) - 1) else RED if r[2] < 0 else BLU, 'c')
    b.step(said.get('q', f'שורה אחת נשארה ריקה: {name}. מסמנים אותה בסימן שאלה.')).w(cx + 74, T[unk], '?', 22, RED, 'c').circ(cx + 75, T[unk] - 10, 17, 18)
    kn = [(r[1], r[2], i) for i, r in enumerate(rows[:-1]) if i != unk]
    S_ = sum(v * s for v, s, _ in kn)
    C_, sgn = rows[-1][1], rows[unk][2]
    D_ = (C_ - S_) * sgn
    assert D_ > 0
    yy = y + 34 + rh * len(rows) + 34
    X_, L_ = x + w - 6, x + 6
    wide = w > 600
    rn = lambda i: 'תחילת השנה' if not i else 'סוף השנה' if i == len(rows) - 1 else ROLLN[re.sub('^(ועוד|פחות): ', '', rows[i][0])]
    wo = 'בלי ' + ROLLN[re.sub('^(ועוד|פחות): ', '', rows[unk][0])]
    term = lambda v, i, c=NAVY: (f2(v), rn(i), c, (cx, T[i]))
    def eq_(lab, yy, parts, c=None, off=0):
        if wide: EQC(b, X_ - tw(lab, 15) - 18, yy, parts, 20, 'r', 13)
        else: EQC(b, L_ + off, yy, parts, 16.5, 'l', 11, w - 26 - off - tw(lab, 15), 360)
    e = f2(kn[0][0]) + ''.join(f' {"+" if s > 0 else "-"} {f2(v)}' for v, s, _ in kn[1:]) + f' = {f2(S_)}'
    lab = 'בלי השורה:'
    if len(kn) > 1:
        b.step(said.get('s', f'מה היינו מקבלים <b>בלי</b> השורה החסרה? {e}.')).w(X_, yy, lab, 15, GREY)
        eq_(lab, yy, [term(kn[0][0], kn[0][2])] + [q for v, s, i in kn[1:] for q in ('+' if s > 0 else '-', term(v, i, BLU if s > 0 else RED))] + ['=', (f2(S_), wo, NAVY)])
        sp = (X_ - tw(lab, 15) - 18 - tw(f2(S_), 20) / 2 if wide else b.eqx - tw(f2(S_), b.eqz) / 2, yy)
        yy += 47
    b.step(said.get('c', f'ומה היתרה {close} בפועל? {f2(C_)}.')).w(X_, yy, 'בפועל:', 15, GREY)
    b._h(['g', cx, round(T[len(rows) - 1] - 6), round(X_ - tw('בפועל:', 15) - 18 - tw(f2(C_), 18) / 2), round(yy - 8), .1, NAVY, f2(C_), 420]).w(X_ - tw('בפועל:', 15) - 18, yy, f2(C_), 18, NAVY).cap(X_ - tw('בפועל:', 15) - 18 - tw(f2(C_), 18) - 14, yy, 'היתרה בסוף השנה', 12, GREY, 'r')
    cp = (X_ - tw('בפועל:', 15) - 18 - tw(f2(C_), 18) / 2, yy)
    yy += 39
    d = f'{f2(C_)} - {f2(S_)} = {f2(D_)}' if sgn > 0 else f'{f2(S_)} - {f2(C_)} = {f2(D_)}'
    b.step(said.get('d', f'ההפרש הוא בדיוק מה שחסר: {d}.')).w(X_, yy, 'ההפרש:', 15, GREY)
    pc_, ps_ = (f2(C_), 'סוף השנה', NAVY, cp), (f2(S_), wo, NAVY, sp if len(kn) > 1 else (cx, T[0]))
    eq_('ההפרש:', yy, ([pc_, '-', ps_] if sgn > 0 else [ps_, '-', pc_]) + ['=', (f2(D_), name, GRN)])
    b.step(said.get('r', f'כותבים בטבלה במקום הריק: {name}, {f2(D_)}.'))
    b._h(['g', round(b.eqx - 30), round(yy - 8), cx, round(T[unk] - 6), .15, GRN, f2(D_), 620])
    b.w(cx, T[unk], f2(D_) if sgn > 0 else f'({f2(D_)})', 19, GRN, 'c').ln(cx - 44, T[unk] + 5, cx + 44, T[unk] + 5, GRN, 3)
    if check:
        yy += 47
        c_ = f2(rows[0][1]) + ''.join(f' {"+" if r[2] > 0 else "-"} {f2(r[1] if r[1] is not None else D_)}' for r in rows[1:-1]) + f' = {f2(C_)}'
        b.step(f'בדיקה: {c_}. הטבלה נסגרת.').w(X_, yy, 'בדיקה:', 15, GREY)
        eq_('בדיקה:', yy, [term(rows[0][1], 0)] + [q for i, r in enumerate(rows[1:-1], 1) for q in ('+' if r[2] > 0 else '-', term(r[1] if r[1] is not None else D_, i, BLU if r[2] > 0 else RED))] + ['=', (f2(C_), 'סוף השנה', GRN)])
        b.yes(X_ - 22, yy + 20, 16)
    b.v = D_
    return yy + 24


ROLLN = {'רכישות': 'הרכישות', 'עלות הפריט שנמכר': 'מה שנמכר', 'הפחת של מה שנמכר': 'הפחת שיצא', 'הפחת של השנה': 'הפחת', 'ערך המלגזה בספרים': 'המלגזה', 'דיבידנד שהוכרז': 'מה שהוכרז', 'דיבידנד ששולם': 'התשלום',
         'רווח נקי': 'רווח נקי', 'הוצאות פחת': 'הפחת'}


def SALE(b, cost, acc, price, y=8, page=0, keys=((), (), ()), acc_say=None, t0=None, loss=0):
    """The sale of a fixed asset: its carrying amount, the gain or loss, and the two places in the statement."""
    ca, g = cost - acc, price - (cost - acc)
    nm = 'רווח הון' if g > 0 else 'הפסד הון'
    nd = nm.replace(' הון', ' ההון')
    inn = 'כבר נמצא בתוך הרווח הנקי' if not loss else 'כבר נמצא בתוך ההפסד הנקי: בלעדיו ההפסד היה גדול יותר'
    (b.page if page else b.step)(t0 or 'שתי טבלאות קטנות. מימין: העלות המופחתת. משמאל: התמורה פחות העלות המופחתת, כלומר רווח הון או הפסד הון.')
    R_ = b.table(450, y, 418, 'כמה הוא שווה בספרים', [('a', 'עלות', ''), ('b', 'פחות: פחת נצבר', ''), ('c', 'עלות מופחתת', 'tot')], 42, 17)
    L_ = b.table(12, y, 418, 'מה קרה במכירה', [('a', 'תמורה', ''), ('b', 'פחות: עלות מופחתת', ''), ('c', '', 'tot')], 42, 17)
    xr, xl = 540, 118
    b.step(f'העלות: {f2(cost)}. זה הסכום ששילמו כשקנו את הנכס.', keys[0]).w(xr, R_['a'], f2(cost), 18, NAVY, 'c')
    b.step(acc_say or f'הפחת הנצבר עד יום המכירה: {f2(acc)}. מפחיתים.', keys[1]).w(xr, R_['b'], f'({f2(acc)})', 18, RED, 'c')
    b.step(f'{f2(cost)} - {f2(acc)} = {f2(ca)}. זו העלות המופחתת: הערך שנשאר בספרים.')
    SIDE(b, y + 182, [(f2(cost), 'עלות', NAVY, (xr, R_['a'])), '-', (f2(acc), 'פחת נצבר', RED, (xr, R_['b'])), '=', (f2(ca), 'עלות מופחתת', BLU)], (xr, R_['c']))
    b.w(xr, R_['c'], f2(ca), 19, BLU, 'c').dbl(xr, R_['c'] + 4.5, f2(ca), 19)
    b.step(f'עוברים לטבלה השמאלית. התמורה: {f2(price)}. זה הכסף שהקונה שילם.', keys[2]).w(xl, L_['a'], f2(price), 18, GRN, 'c')
    b.step(f'הנכס שיצא מן הספרים היה רשום ב-{f2(ca)}. מעבירים את הסכום ומפחיתים.').arr(xr - 54, R_['c'] - 10, 440, L_['b'] - 6, .1, AMB, f2(ca)).w(xl, L_['b'], f'({f2(ca)})', 18, RED, 'c')
    q_ = STOPS.get(b.key, {}).get('sale')
    if q_: b.stop(q_, (), xl, L_['c'] + 2)
    b.step((f'{f2(price)} - {f2(ca)} = {sg(g)}. ' + ('קיבלנו יותר מן הערך בספרים: <b>רווח הון</b>.' if g > 0 else 'קיבלנו פחות מן הערך בספרים: <b>הפסד הון</b>.')))
    SIDE(b, y + 182, [(f2(price), 'התמורה', GRN, (xl, L_['a'])), '-', (f2(ca), 'עלות מופחתת', RED, (xl, L_['b'])), '=', (sg(g), nm, BLU if g > 0 else RED)], (xl, L_['c']))
    b.w(416, L_['c'], nm, 18, NAVY).w(xl, L_['c'], sg(g), 19, BLU if g > 0 else RED, 'c').ringt(xl, L_['c'], sg(g), 19)
    y2 = y + 34 + 126 + 24
    b.step('עכשיו הדוח על תזרימי המזומנים. המכירה נספרת פעם אחת, בהשקעה. בנוסף רושמים התאמה לרווח, בגין רווח ההון או הפסד ההון.').r(12, y2, 856, 58, '#fff4ef', '#efc7b8').r(12, y2 + 66, 856, 58, '#eef7f1', '#b9dcc6')
    b._s(['p', 854, y2 + 37, 'בפעילות שוטפת', 18, 900, NAVY, 'r']); b._s(['p', 854, y2 + 103, 'בפעילות השקעה', 18, 900, NAVY, 'r'])
    q_ = STOPS.get(b.key, {}).get('neutral')
    if q_: b.stop(q_, (), xl, y2 + 38)
    b.step(f'{nd} {inn}. מנטרלים אותו בסימן הפוך: {sg(-g)}.').w(690, y2 + 37, f'נטרול {nd}, בסימן הפוך', 17, GREY).arr(xl, L_['c'] + 16, xl, y2 + 8, 0, AMB, f2(abs(g))).w(xl, y2 + 38, sg(-g), 20, BLU if g < 0 else RED, 'c')
    q_ = STOPS.get(b.key, {}).get('invest')
    if q_: b.stop(q_, (), xl, y2 + 104)
    b.step(f'כל התמורה, {f2(price)}, היא כסף שנכנס ממכירת נכס. לא העלות המופחתת, ולא {nd}.').w(690, y2 + 103, 'כל התמורה שהתקבלה', 17, GREY).arr(40, L_['a'] - 2, 40, y2 + 92, .04, GRN, f2(price)).w(xl, y2 + 104, f2(price), 20, GRN, 'c').ringt(xl, y2 + 104, f2(price), 20)
    b.g = g
    return y2 + 132


def AXL(b, x0, x1, y, w=3.4):
    """A time axis: from left to right, with an arrow head where time goes on."""
    return b.ln(x0, y, x1, y, NAVY, w).ln(x1 - 17, y - 10, x1, y, NAVY, w).ln(x1 - 17, y + 10, x1, y, NAVY, w)


def FLOWH(b, profit, y=30, tmp=1, keys=(), say='מתחילים תמיד מן הרווח הנקי: {p}. ממנו עוברים דרך ההתאמות, ומגיעים לתזרים מפעילות שוטפת.'):
    """The way of the indirect approach: the net profit, the adjustments, the cash flow. It is drawn first, and leaves with the next click."""
    b.step(say.format(p=f2(profit)), keys, tmp)
    for x, w_, t, v, c in ((752, 200, 'רווח נקי', f2(profit), NAVY), (482, 200, 'התאמות לרווח', '?', AMB), (166, 292, 'תזרים מפעילות שוטפת', '?', GRN)):
        BOX(b, x - w_ / 2, y, w_, 84, c); b.w(x, y + 33, t, 18.5, c, 'c').w(x, y + 67, v, 22, c, 'c')
    return b.arr(646, y + 42, 590, y + 42, 0, NAVY).arr(376, y + 42, 320, y + 42, 0, NAVY)


def NOADJ(b, x, y, z=16.5, g=0):
    """The same amount in the profit and in the till: said in full, never "no adjustment", which can be read as "they do not match". g: in two lines."""
    if not g: return b.w(x, y, 'אין צורך לבצע תיאום לרווח', z, GRN, 'c')
    return b.w(x, y - g, 'אין צורך לבצע', z, GRN, 'c').w(x, y + g, 'תיאום לרווח', z, GRN, 'c')


def CASE(b, y, nm, q, title, keys, till='בקופה, השנה'):
    """One case of the ladder: the net profit, one item, and the cash flow."""
    X = (520, 362, 150)
    p_, c_ = q[3], q[4]
    a = c_ - p_
    tot = 200000 + a
    b.step(f'{nm}: {q[0]}. מתחילים ברווח הנקי: 200,000.', keys)
    T = b.table(12, y, 856, title, [('n', '', ''), ('a', '', ''), ('t', 'תזרים מפעילות שוטפת', 'tot')], 43, 17.5, cols=list(zip(X, ('בתוך הרווח', till, 'הסכום'))))
    b.w(854, T['n'], 'רווח נקי', 18, NAVY).w(X[2], T['n'], '200,000', 19, NAVY, 'c')
    col = lambda v: GREY if v == 0 else BLU if v > 0 else RED
    b.step(q[5]).w(854, T['a'], q[0], 18, NAVY).w(X[0], T['a'], sg(p_), 18, col(p_), 'c')
    b.step(q[6]).w(X[1], T['a'], sg(c_), 18, col(c_), 'c')
    b.stop('צריך לבצע תיאום לרווח? ואם כן, בפלוס או במינוס?', (), X[2], T['a'] + 2)
    b.step(q[7])
    if a: b.w(X[2], T['a'], aj(a, 1), 19, col(a), 'c')
    else: NOADJ(b, X[2], T['a'])
    b.step((f'200,000 {"+" if a > 0 else "-"} {f2(abs(a))} = {f2(tot)}.' if a else 'אין שורה נוספת, ולכן התזרים שווה לרווח הנקי.') + f' התזרים מפעילות שוטפת: {f2(tot)}.').w(X[2], T['t'], f2(tot), 20, GRN, 'c').dbl(X[2], T['t'] + 5, f2(tot), 20)
    return tot


def ARCS(b, start, end, annual, cost, life, y=190, page=0, end_lab='', keys=((), ()), scrap=0, tail=1):
    """Depreciation on a time axis, from left to right: an arc over each reporting year with its amount, and the months under the axis."""
    base = cost - scrap
    assert abs(base / life - annual) < 1e-6
    (b.page if page else b.step)(f'קודם הפחת של שנה מלאה: {f2(cost)} - {f2(scrap)} = {f2(base)}. מחלקים ב-{life} שנים.' if scrap else f'קודם הפחת של שנה מלאה. מחלקים את העלות, {f2(cost)}, ב-{life} שנים.', keys[0])
    b.w(860, 42, 'פחת לשנה מלאה:', 18, NAVY).fe(520, 38, f2(cost) if not scrap else f'{f2(cost)} - {f2(scrap)}', str(life), f2(annual), 18, ring=True)
    P_ = []
    for yr in range(start[0], end[0] + 1):
        a = start[1] if yr == start[0] else 1
        z = end[1] if yr == end[0] else 13
        if z > a: P_.append((yr, z - a))
    tot = sum(m for _, m in P_)
    n = len(P_)
    W_ = [max(m, 5) for _, m in P_]
    x0, x1 = 50, 806
    k = (x1 - x0) / sum(W_)
    X = [x0]
    for w_ in W_: X.append(X[-1] + w_ * k)
    d1 = f'1.{start[1]}.{start[0]}'
    b.step(f'מציירים ציר זמן, משמאל לימין. החץ מראה לאן הזמן מתקדם. מתחילים לספור ביום שבו הנכס זמין לשימוש: {d1}.', keys[1])
    AXL(b, x0 - 16, x1 + 50, y).ln(x0, y - 11, x0, y + 11, RED, 4).w(x0 + 22, y + 62, d1, 15, RED, 'c')
    b.step(f'ועוצרים ביום המכירה: {end_lab}.', keys[2] if len(keys) > 2 else ()).ln(x1, y - 11, x1, y + 11, RED, 4).w(x1 - 10, y + 62, end_lab, 15, RED, 'c')
    b.step('מסמנים את סוף כל שנה, 31.12. בין הסימנים נמצאות השנים.')
    for x in X[1:-1]: b.ln(x, y - 8, x, y + 8, NAVY, 3)
    for i, (yr, m) in enumerate(P_): b.w((X[i] + X[i + 1]) / 2, y - 14 if k * W_[i] < 60 else y - 12, str(yr), 14, GREY, 'c')
    run = 0
    full = [i for i, (_, m) in enumerate(P_) if m == 12]
    done = set()
    h = 38
    for i, (yr, m) in enumerate(P_):
        if i in done: continue
        v = annual * m / 12
        assert v == int(v)
        if m == 12:
            b.step(f'{"השנים המלאות" if len(full) > 1 else "שנה מלאה"}, {f"{P_[full[0]][0]} עד {P_[full[-1]][0]}" if len(full) > 1 else yr}: {f2(annual)}{" בכל שנה" if len(full) > 1 else ""}.')
            for j in full:
                b.arc(X[j] + 3, y - 30, X[j + 1] - 3, y - 30, h).w((X[j] + X[j + 1]) / 2, y - 30 - h - 9, f2(annual), min(17, 17 * (k * W_[j] - 8) / tw(f2(annual), 17)), BLU, 'c').w((X[j] + X[j + 1]) / 2, y + 28, '12', 14, GREY, 'c')
                done.add(j)
        else:
            HM = ' ינואר פברואר מרץ אפריל מאי יוני יולי אוגוסט ספטמבר אוקטובר נובמבר דצמבר'.split(' ')
            a_, z_ = (start[1] if yr == start[0] else 1), (end[1] if yr == end[0] else 13) - 1
            wh = f'הנכס זמין לשימוש מ-{d1}, ולכן {HM[a_]} כבר נספר' if yr == start[0] else f'הנכס נמכר ב-{end_lab}, ולכן {HM[z_]} הוא החודש האחרון שנספר'
            part = {3: 'רבע שנה', 4: 'שליש שנה', 6: 'חצי שנה', 8: 'שני שלישים של שנה', 9: 'שלושה רבעים של שנה'}[m]
            b.step(f'שנת {yr}: {wh}. מ{HM[a_]} עד {HM[z_]}: {m} חודשים מתוך 12, כלומר {part}. {f2(annual)} × {m / 12:g} = {f2(v)}.')
            b.arc(X[i] + 3, y - 30, X[i + 1] - 3, y - 30, h, AMB).w((X[i] + X[i + 1]) / 2, y - 30 - h - 9, f2(v), min(17, 17 * (k * W_[i] - 4) / tw(f2(v), 17)), AMB, 'c').w((X[i] + X[i + 1]) / 2, y + 28, f'{m}', 14, GREY, 'c')
        run += v
    A_ = annual * tot / 12
    pr = [annual * m / 12 for _, m in P_]
    e = ' + '.join(f2(v) for v in pr) + f' = {f2(A_)}'
    b.step(f'מחברים את כל הקשתות: {e}. זה הפחת הנצבר ביום המכירה.').w(860, y + 118, 'פחת נצבר:', 18, NAVY)
    mid = lambda i: ((X[i] + X[i + 1]) / 2, y - 30 - h - 9)
    q = EQC(b, 846 - tw('פחת נצבר:', 18), y + 118, [x for i, v in enumerate(pr) for x in ((['+'] if i else []) + [(f2(v), str(P_[i][0]), AMB if P_[i][1] < 12 else BLU, mid(i))])] + ['=', (f2(A_), 'הפחת הנצבר', NAVY)], 18, 'r', 12.5, 700, 330)
    b.ringt(*q[-1], f2(A_), b.eqz)
    if tail:
        yv = f'{tot / 12:g}'
        b.step(f'בדיקה מהירה: {tot} חודשים הם {yv} שנים. {f2(annual)} × {yv} = {f2(A_)}.').w(860, y + 170, 'בדיקה:', 16, GREY).w(764, y + 170, f'{f2(annual)} × {yv} = {f2(A_)}', 17, GREY).yes(764 - tw(f'{f2(annual)} × {yv} = {f2(A_)}', 17) - 20, y + 170, 18)
    b.v = A_
    return y + 188


def ITEMS(b, rows, heads=('הפריט', 'מה קרה כאן?', 'הפעילות', 'הסימן'), rh=None, t0=None, y=8, X=(452, 236, 72), page=0, marks=None):
    """Items sorted one after the other. rows: (label, cue, activity, sign, said of the cue, said of the place, keys). marks: the right answer among options gets a tick."""
    n = len(rows)
    rh = rh or min(74, 540 / n)
    (b.page if page else b.step)(t0 or 'עוברים על הפריטים אחד אחד. על כל אחד שואלים את שלוש השאלות.')
    T = b.table(12, y, 856, heads[0], [(i, '', '') for i in range(n)], rh, 17, cols=list(zip(X, heads[1:])))
    for i, (lab, cue, act, s_, y1, y2, *k) in enumerate(rows):
        t = T[i]
        b.step(y1, k[0] if k else ())
        ww(b, 854, t, lab, 17, 854 - X[0] - 118); ww(b, X[0], t, cue, 15.5, 200, GREY, 'c')
        b.step(y2)
        c = {'השקעה': BLU, 'מימון': AMB, 'שוטפת': GRN}.get(act, GREY)
        ww(b, X[1], t, act, 19, 170, c, 'c')
        if s_ in ('✓', '✗'): (b.yes if s_ == '✓' else b.no)(X[2], t + 1, 23)
        elif s_: b.w(X[2], t, s_, 21 if len(s_) < 4 else 16, RED if s_[0] == '(' else GRN, 'c')
    return y + 34 + rh * n


def CLAIMSP(b, items, **k):
    """The claims on a clean page, after a calculation."""
    def f(t, u=(), tmp=0):
        del b.step
        return b.page('דף חדש. ' + t, u)
    b.step = f
    return CLAIMS(b, items, **k)


def WRONG(b, y, items, t0=None):
    """The wrong options, one on each click: where its figure comes from. items: (short label, what is said, calculation).
    Up to three short ones side by side, the calculation under the label. Three with a long one: a line for each. Four: two on a line."""
    n = len(items)
    w_ = 850 / n
    long_ = any(tw(c, 15.5) > w_ + 4 for *_, c in items)
    k = 2 if n > 3 else 1
    grid = n > 3 or long_
    for i, (t, say, c) in enumerate(items):
        x, yy = (860 - i % k * 432, y + i // k * 28) if grid else (860 - i * w_, y)
        z = 16.5 if grid else fit_(t, 17, w_ - 46)
        b.step((t0 + ' ' if t0 and not i else '') + say)
        b.w(x, yy, t, z, GREY).no(x - tw(t, z) - 18, yy + 1, 17)
        if grid: ww(b, x - tw(t, z) - 38, yy, c, 16, (410 if k == 2 else 840) - tw(t, z) - 38, GREY)
        else: ww(b, x, y + 27, c, 15.5, w_ - 14, GREY)
    return b
