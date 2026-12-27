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


WHY = {'הוצאה בלי כסף': 'הוצאה שלא יצא בה כסף: ', 'הפסד בלי כסף': 'הפסד שלא יצא בו כסף: ', 'הכנסה בלי כסף': 'הכנסה שלא נכנס בה כסף: ', 'רווח בלי כסף': 'רווח שלא נכנס בו כסף: ', 'כסף יצא': 'כסף יצא, ולכן ',
       'כסף נכנס': 'כסף נכנס, ולכן ', 'כסף יצא לנכס': 'כסף יצא, ולכן ', 'נכס עלה': 'נכס שעלה, הפוך לכיוון: ', 'נכס ירד': 'נכס שירד, הפוך לכיוון: ', 'התחייבות עלתה': 'התחייבות שעלתה, באותו כיוון: ',
       'התחייבות ירדה': 'התחייבות שירדה, באותו כיוון: ', 'כסף חזר': 'כסף חזר למלווים: ', 'כסף מן הבנק': 'כסף נכנס מן הבנק: ', 'כסף מן הבעלים': 'כסף נכנס מן הבעלים: ', 'כסף מן המשקיעים': 'כסף נכנס מן המשקיעים: ',
       'ייספר בהשקעה': 'הוא כבר בתוך הרווח הנקי: ', 'נקודת המוצא': '', 'כל התמורה': 'כסף נכנס, כל התמורה: ', 'רק מה ששולם': 'כסף יצא אל הבעלים: ', 'התמורה, לא הנקוב': 'כסף נכנס מן הבעלים: '}


def full_(t, why):
    """A sign alone ('במינוס.') says too little: the reason of the row is said before it."""
    w = WHY.get(why, '')
    if not w: return t
    m = re.fullmatch(r'(?:(שוטפת|השקעה|מימון), )?(?:הפוך: |אותו כיוון: |נכס, הפוך לכיוון: )?(במינוס|בפלוס|מוסיפים|מפחיתים)\.', t)
    return t if not m else (f'{m[1]}. ' if m[1] else '') + w + m[2] + '.'


def CF(b, title, rows, tot, total, y=8, rh=None, page=0, t0=None, one=0, cue='למה?', u0=(), last='הסכום המצטבר האחרון הוא התשובה: {t}.'):
    """A column of the statement, written line after line with a running total.
    rows: (label, value or None, cue, what is said of the event, what is said of the sign, keys). None: the figure does not belong here."""
    n = len(rows)
    rh = rh or min(48, max(33, 400 / (n + 1)))
    (b.page if page else b.step)(t0 or 'פותחים טבלה. שורה לכל נתון, ובסוף הסכום.', u0)
    T = b.table(12, y, 856, title, [(i, '', '') for i in range(n)] + [('t', tot, 'tot')], rh, 17, cols=[(445, cue), (252, 'בתזרים'), (88, 'עד כאן')])
    run = 0
    for i, (lab, v, why, s1, s2, *k) in enumerate(rows):
        k = k[0] if k else ()
        b.step(s1, k)
        ww(b, 854, T[i], lab, 17, 286, NAVY if v is not None else GREY)
        if v is None:
            if not one: ww(b, 445, T[i], why, 15, 205, GREY, 'c'); b.step(s2)
            else: ww(b, 445, T[i], why, 15, 205, GREY, 'c')
            b.w(252, T[i], 'לא כאן', 15, GREY, 'c').no(182, T[i] + 1, 16)
            continue
        run += v
        if why: ww(b, 445, T[i], why, 15, 205, GREY, 'c')
        if s2 and not one: b.step(full_(s2, why) + (f' עד כאן: {sg(run)}.' if i else ''))
        b.w(252, T[i], sg(v), 18, BLU if v > 0 else RED, 'c').w(88, T[i], sg(run), 15.5, GREY, 'c')
    assert run == total, (b.key, title, run)
    b.step(last.format(t=sg(run))).w(252, T['t'], sg(run), 19, GRN if run > 0 else RED, 'c').dbl(252, T['t'] + 4.5, sg(run), 19)
    return y + 34 + rh * (n + 1)


def COLS(b, title, heads, rows, totals, y=8, rh=None, page=0, t0=None, sumz=16):
    """Two or three columns: each figure goes to its own activity. rows: (label, column or None, value, cue, said of the event, said of the place and the sign, keys)."""
    n, m = len(rows), len(heads)
    X = (262, 96) if m == 2 else (366, 226, 86)
    cx, cw, lw = (460, 190, 280) if m == 2 else (512, 148, 254)
    rh = rh or min(44, max(31, (400 if m == 2 else 420) / (n + 1)))
    (b.page if page else b.step)(t0 or 'פותחים טבלה עם טור לכל פעילות. כל נתון ייכנס לטור אחד.')
    T = b.table(12, y, 856, title, [(i, '', '') for i in range(n)] + [('t', 'סך הכול', 'tot')], rh, 17, cols=[(cx, 'למה?')] + list(zip(X, heads)))
    C = [[] for _ in heads]
    for i, (lab, c, v, why, s1, s2, *k) in enumerate(rows):
        b.step(s1, k[0] if k else ())
        ww(b, 854, T[i], lab, 17, lw, NAVY if c is not None else GREY)
        if why: ww(b, cx, T[i], why, 14.5, cw, GREY, 'c')
        if c is None: b.step(s2).w(sum(X[:2]) / 2, T[i], 'לא בתזרים', 15, GREY, 'c').no(X[1] - 22, T[i] + 1, 16); continue
        if s2: b.step(full_(s2, why))
        b.w(X[c], T[i], sg(v), 17.5, BLU if v > 0 else RED, 'c')
        C[c].append(v)
    yy = y + 34 + rh * (n + 1) + 34
    COL_ = {'שוטפת': 'טור הפעילות השוטפת', 'השקעה': 'טור פעילות ההשקעה', 'מימון': 'טור פעילות המימון'}
    for c, hd in enumerate(heads):
        assert sum(C[c]) == totals[c], (b.key, hd, sum(C[c]))
        e1, e2, sa, sm = plus_minus(C[c])
        neg = '-' + ' - '.join(f2(-v) for v in C[c] if v < 0) + f' = {sg(-sm)}'
        f_ = sg(totals[c])
        put = lambda: b.w(X[c], T['t'], f_, 18, GRN if totals[c] > 0 else RED, 'c').dbl(X[c], T['t'] + 4.5, f_, 18)
        if len(C[c]) == 1: b.step(f'ב{COL_[hd]} יש סכום אחד בלבד: {f_}.'); put(); continue
        nm = f'{hd}:'
        ex = lambda t, k: ww(b, 846 - tw(nm, sumz) - k * 12, yy, t, sumz, 846 - tw(nm, sumz) - 24, BLU if not k else RED if totals[c] < 0 else NAVY)
        if not sm: b.step(f'סוכמים את {COL_[hd]}: {e1}.').w(860, yy, nm, sumz, NAVY); ex(e1, 0); put(); yy += 34; continue
        if sum(v > 0 for v in C[c]) > 1:
            b.step(f'סוכמים את {COL_[hd]}. קודם את כל התוספות: {e1}.').w(860, yy, nm, sumz, NAVY); ex(e1, 0)
            yy += 32
            b.step(f'ומהן מפחיתים את כל מה שבסוגריים: {e2}.'); ex(e2, 0); put()
        else:
            b.step(f'סוכמים את {COL_[hd]}: {e2}.' if sa else f'ב{COL_[hd]} כל השורות במינוס. {neg}.').w(860, yy, nm, sumz, NAVY); ex(e2 if sa else neg, 1 if totals[c] < 0 else 0); put()
        yy += 34
    return yy


def TWO(b, rows, y=8, rh=None, t0=None, page=0, heads=('ברווח', 'בקופה', 'ההתאמה')):
    """An event in the profit and in the till, and the adjustment between them. rows: (label, small words, profit, cash, [said of the profit, of the cash, of the adjustment], keys)."""
    (b.page if page else b.step)(t0 or 'על כל אירוע נשאל שתי שאלות: מה הוא עשה לרווח, ומה הוא עשה לקופה.')
    X = (470, 290, 100)
    rh = rh or min(92, 400 / len(rows))
    T = b.table(12, y, 856, 'האירוע', [(i, '', '') for i in range(len(rows))], rh, 18, cols=list(zip(X, heads)))
    for i, (lab, sm, p_, c_, say, *k) in enumerate(rows):
        t = T[i]
        b.step(say[0], k[0] if k else ())
        ww(b, 854, t - (12 if sm else 0), lab, 18, 300)
        if sm and len(say) < 4: ww(b, 854, t + 15, sm, 14.5, 300, GREY)
        b.w(X[0], t, sg(p_), 20, BLU if p_ > 0 else RED if p_ < 0 else GREY, 'c')
        b.step(say[1]).w(X[1], t, sg(c_), 20, BLU if c_ > 0 else RED if c_ < 0 else GREY, 'c')
        a_ = c_ - p_
        if len(say) > 3: b.step(say[2]); ww(b, 854, t + 15, sm, 14.5, 300, RED)
        b.step(say[-1])
        b.arr(X[0] - tw(sg(p_), 20) / 2 - 12, t - 8, X[1] + tw(sg(c_), 20) / 2 + 16, t - 8, .3, AMB).w(X[2], t, sg(a_), 21, GRN if a_ > 0 else RED, 'c').ringt(X[2], t, sg(a_), 21)
    return y + 34 + rh * len(rows)


def BAL(b, rows, unit='', y=8, rh=44, page=0, t0=None, title='היתרה', cards=None):
    """Two balances, the change between them, and only then its sign. rows: (label, at the start, at the end, asset?, what happened, keys)."""
    (b.page if page else b.step)(t0 or 'כשנתונות שתי יתרות, פותחים טבלה: תחילת השנה, סוף השנה, השינוי. בכל שורה: קודם השינוי ביתרה, ורק אחריו הסימן בתזרים.')
    X = (560, 432, 286, 100)
    T = b.table(12, y, 856, title, [(i, '', '') for i in range(len(rows))], rh, 17, cols=list(zip(X, ('תחילת השנה', 'סוף השנה', 'השינוי', 'בתזרים'))))
    out = []
    for i, (lab, o, e, a, say, *k) in enumerate(rows):
        t, d = T[i], e - o
        v = -d if a else d
        out.append(v)
        b.step(f'{lab}: בתחילת השנה {f2(o)}, ובסוף השנה {f2(e)}. מעתיקים.', k[0] if k else ())
        if i in (cards or {}): b.card(*cards[i])
        ww(b, 854, t, lab, 16.5, 212); b.w(X[0], t, f2(o), 17.5, NAVY, 'c').w(X[1], t, f2(e), 17.5, NAVY, 'c')
        b.step(f'השינוי הוא תמיד סוף השנה פחות תחילת השנה: {f2(e)} - {f2(o)} = {sg(d)}. היתרה {"עלתה" if d > 0 else "ירדה"}.').w(X[2], t, sg(d), 17.5, NAVY, 'c')
        (b.up if d > 0 else b.down)(X[2] + 66, t - 7, BLU if d > 0 else RED, 24)
        b.step(say + (' נכס: הפוך לכיוון.' if a else ' התחייבות: באותו כיוון.')).arr(X[2] - tw(sg(d), 17.5) / 2 - 12, t - 7, X[3] + tw(sg(v), 18.5) / 2 + 16, t - 7, 0, GREY).w(X[3], t, sg(v), 18.5, BLU if v > 0 else RED, 'c')
    b.v = out
    return y + 34 + rh * len(rows)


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
    kn = [(r[1], r[2]) for i, r in enumerate(rows[:-1]) if i != unk]
    S_ = sum(v * s for v, s in kn)
    C_, sgn = rows[-1][1], rows[unk][2]
    D_ = (C_ - S_) * sgn
    assert D_ > 0
    yy = y + 34 + rh * len(rows) + 36
    X_, L_ = x + w - 6, x + 6
    wide = w > 600
    def eq_(lab, yy, t, z, c, off=0):
        if wide: ww(b, X_ - tw(lab, 15) - 18, yy, t, z + 3, w - 60 - tw(lab, 15), c)
        else: ww(b, L_ + off, yy, t, z, w - 26 - off - tw(lab, 15), c, 'l')
    e = f2(kn[0][0]) + ''.join(f' {"+" if s > 0 else "-"} {f2(v)}' for v, s in kn[1:]) + f' = {f2(S_)}'
    lab = 'בלי השורה החסרה:'
    if len(kn) > 1:
        b.step(said.get('s', f'מה היינו מקבלים <b>בלי</b> השורה החסרה? {e}.')).w(X_, yy, lab, 15, GREY)
        eq_(lab, yy, e, 16.5, NAVY)
        yy += 36
    b.step(said.get('c', f'ומה היתרה {close} בפועל? {f2(C_)}.')).w(X_, yy, 'בפועל:', 15, GREY); eq_('בפועל:', yy, f2(C_), 17, NAVY)
    yy += 36
    d = f'{f2(C_)} - {f2(S_)} = {f2(D_)}' if sgn > 0 else f'{f2(S_)} - {f2(C_)} = {f2(D_)}'
    b.step(said.get('d', f'ההפרש הוא בדיוק מה שחסר: {d}.')).w(X_, yy, 'ההפרש:', 15, GREY)
    eq_('ההפרש:', yy, d, 16.5, GRN)
    b.step(said.get('r', f'כותבים בטבלה במקום הריק: {name}, {f2(D_)}.')).w(cx, T[unk], f2(D_) if sgn > 0 else f'({f2(D_)})', 19, GRN, 'c').ln(cx - 44, T[unk] + 5, cx + 44, T[unk] + 5, GRN, 3)
    if check:
        yy += 36
        c_ = f2(rows[0][1]) + ''.join(f' {"+" if r[2] > 0 else "-"} {f2(r[1] if r[1] is not None else D_)}' for r in rows[1:-1]) + f' = {f2(C_)}'
        b.step(f'בדיקה: {c_}. הטבלה נסגרת.').w(X_, yy, 'בדיקה:', 15, GREY)
        eq_('בדיקה:', yy, c_, 16.5, NAVY, 26); b.yes(X_ - tw('בדיקה:', 15) - 18 - tw(c_, 19.5) - 22 if wide else L_ + 8, yy, 17)
    b.v = D_
    return yy + 22


def SALE(b, cost, acc, price, y=8, page=0, keys=((), (), ()), acc_say=None, t0=None, loss=0):
    """The sale of a fixed asset: its carrying amount, the gain or loss, and the two places in the statement."""
    ca, g = cost - acc, price - (cost - acc)
    nm = 'רווח הון' if g > 0 else 'הפסד הון'
    nd = nm.replace(' הון', ' ההון')
    inn = 'כבר נמצא בתוך הרווח הנקי' if not loss else 'כבר נמצא בתוך ההפסד הנקי: בלעדיו ההפסד היה גדול יותר'
    (b.page if page else b.step)(t0 or 'שתי טבלאות קטנות. מימין: כמה שווה הנכס בספרים. משמאל: בכמה הוא נמכר ביחס לזה.')
    R_ = b.table(450, y, 418, 'כמה הוא שווה בספרים', [('a', 'עלות', ''), ('b', 'פחות: פחת נצבר', ''), ('c', 'עלות מופחתת', 'tot')], 42, 17)
    L_ = b.table(12, y, 418, 'מה קרה במכירה', [('a', 'תמורה', ''), ('b', 'פחות: עלות מופחתת', ''), ('c', '', 'tot')], 42, 17)
    xr, xl = 540, 118
    b.step(f'העלות: {f2(cost)}. זה הסכום ששילמו כשקנו את הנכס.', keys[0]).w(xr, R_['a'], f2(cost), 18, NAVY, 'c')
    b.step(acc_say or f'הפחת הנצבר עד יום המכירה: {f2(acc)}. מפחיתים.', keys[1]).w(xr, R_['b'], f'({f2(acc)})', 18, RED, 'c')
    b.step(f'{f2(cost)} - {f2(acc)} = {f2(ca)}. זו העלות המופחתת: הערך שנשאר בספרים.').w(xr, R_['c'], f2(ca), 19, BLU, 'c').dbl(xr, R_['c'] + 4.5, f2(ca), 19)
    b.step(f'עוברים לטבלה השמאלית. התמורה: {f2(price)}. זה הכסף שהקונה שילם.', keys[2]).w(xl, L_['a'], f2(price), 18, GRN, 'c')
    b.step(f'הנכס שיצא מן הספרים היה רשום ב-{f2(ca)}. מעבירים את הסכום ומפחיתים.').arr(xr - 54, R_['c'] - 10, 440, L_['b'] - 6, .1, AMB).w(xl, L_['b'], f'({f2(ca)})', 18, RED, 'c')
    b.step((f'{f2(price)} - {f2(ca)} = {sg(g)}. ' + ('קיבלנו יותר מן הערך בספרים: <b>רווח הון</b>.' if g > 0 else 'קיבלנו פחות מן הערך בספרים: <b>הפסד הון</b>.'))).w(416, L_['c'], nm, 18, NAVY).w(xl, L_['c'], sg(g), 19, BLU if g > 0 else RED, 'c').ringt(xl, L_['c'], sg(g), 19)
    y2 = y + 34 + 126 + 24
    b.step('עכשיו הדוח על תזרימי המזומנים. המכירה נכנסת לשני מקומות.').r(12, y2, 856, 58, '#fff4ef', '#efc7b8').r(12, y2 + 66, 856, 58, '#eef7f1', '#b9dcc6')
    b._s(['p', 854, y2 + 37, 'בפעילות שוטפת', 18, 900, NAVY, 'r']); b._s(['p', 854, y2 + 103, 'בפעילות השקעה', 18, 900, NAVY, 'r'])
    b.step(f'{nd} {inn}. מנטרלים אותו בפעילות השוטפת, בסימן הפוך: {sg(-g)}.').w(690, y2 + 37, f'נטרול {nd}, בסימן הפוך', 17, GREY).arr(xl, L_['c'] + 16, xl, y2 + 8, 0, AMB).w(xl, y2 + 38, sg(-g), 20, BLU if g < 0 else RED, 'c')
    b.step(f'כל התמורה, {f2(price)}, היא כסף שנכנס ממכירת נכס. לא העלות, ולא הרווח.').w(690, y2 + 103, 'כל התמורה שהתקבלה', 17, GREY).arr(40, L_['a'] - 2, 40, y2 + 92, .04, GRN).w(xl, y2 + 104, f2(price), 20, GRN, 'c').ringt(xl, y2 + 104, f2(price), 20)
    b.g = g
    return y2 + 132


def ARCS(b, start, end, annual, cost, life, y=190, page=0, end_lab='', keys=((), ()), scrap=0, tail=1):
    """Depreciation on a time axis, from right to left: an arc over each reporting year with its amount, and the months under the axis."""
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
    x0, x1 = 820, 60
    k = (x0 - x1) / sum(W_)
    X = [x0]
    for w_ in W_: X.append(X[-1] - w_ * k)
    d1 = f'1.{start[1]}.{start[0]}'
    b.step(f'מציירים ציר זמן, מימין לשמאל. מתחילים לספור ביום שבו הנכס זמין לשימוש: {d1}.', keys[1]).ln(x0 + 16, y, x1 - 10, y, NAVY, 3.2).ln(x0, y - 11, x0, y + 11, RED, 4).w(x0 - 22, y + 62, d1, 15, RED, 'c')
    b.step(f'ועוצרים ביום המכירה: {end_lab}.', keys[2] if len(keys) > 2 else ()).ln(x1, y - 11, x1, y + 11, RED, 4).w(x1 + 24, y + 62, end_lab, 15, RED, 'c')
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
                b.arc(X[j] - 3, y - 30, X[j + 1] + 3, y - 30, h).w((X[j] + X[j + 1]) / 2, y - 30 - h - 9, f2(annual), min(17, 17 * (k * W_[j] - 8) / tw(f2(annual), 17)), BLU, 'c').w((X[j] + X[j + 1]) / 2, y + 28, '12', 14, GREY, 'c')
                done.add(j)
        else:
            HM = ' ינואר פברואר מרץ אפריל מאי יוני יולי אוגוסט ספטמבר אוקטובר נובמבר דצמבר'.split(' ')
            a_, z_ = (start[1] if yr == start[0] else 1), (end[1] if yr == end[0] else 13) - 1
            wh = f'הנכס הגיע ב-{d1}, ולכן {HM[a_]} כבר נספר' if yr == start[0] else f'הנכס נמכר ב-{end_lab}, ולכן {HM[z_]} הוא החודש האחרון שנספר'
            part = {3: 'רבע שנה', 4: 'שליש שנה', 6: 'חצי שנה', 8: 'שני שלישים של שנה', 9: 'שלושה רבעים של שנה'}[m]
            b.step(f'שנת {yr}: {wh}. מ{HM[a_]} עד {HM[z_]}: {m} חודשים מתוך 12, כלומר {part}. {f2(annual)} × {m / 12:g} = {f2(v)}.')
            b.arc(X[i] - 3, y - 30, X[i + 1] + 3, y - 30, h, AMB).w((X[i] + X[i + 1]) / 2, y - 30 - h - 9, f2(v), min(17, 17 * (k * W_[i] - 4) / tw(f2(v), 17)), AMB, 'c').w((X[i] + X[i + 1]) / 2, y + 28, f'{m}', 14, GREY, 'c')
        run += v
    A_ = annual * tot / 12
    pr = [annual * m / 12 for _, m in P_]
    e = ' + '.join(f2(v) for v in pr) + f' = {f2(A_)}'
    b.step(f'מחברים את כל הקשתות: {e}. זה הפחת הנצבר ביום המכירה.').w(860, y + 118, 'פחת נצבר:', 18, NAVY)
    xe = 846 - tw('פחת נצבר:', 18); ze = fit_(e, 18, xe - 12); b.w(xe, y + 118, e, round(ze, 2), BLU).dbl(xe - tw(f2(A_), ze) / 2, y + 123, f2(A_), ze)
    if tail:
        yv = f'{tot / 12:g}'
        b.step(f'בדיקה מהירה: {tot} חודשים הם {yv} שנים. {f2(annual)} × {yv} = {f2(A_)}.').w(860, y + 158, 'בדיקה:', 16, GREY).w(764, y + 158, f'{f2(annual)} × {yv} = {f2(A_)}', 17, GREY).yes(764 - tw(f'{f2(annual)} × {yv} = {f2(A_)}', 17) - 20, y + 158, 18)
    b.v = A_
    return y + 176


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
