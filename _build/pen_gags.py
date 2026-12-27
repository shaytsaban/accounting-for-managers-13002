# Small original cartoons in the middle of a board. They come after an effort, say one line, and the next click wipes them.
# They never stand on data and never give an answer away: the free place is searched here, from the ink that is on the board at that moment.
DOO = dict(
 crate=['M10 28L82 28L82 92L10 92L10 28', 'M10 28L26 10L98 10L82 28', 'M98 10L98 74L82 92', 'M10 42L82 42', 'M34 56L34 62', 'M58 56L58 62', 'M37 74C42 80 50 80 55 74', 'M28 92L26 106L17 106', 'M62 92L64 106L73 106', 'M10 66L-6 56', 'M98 46L112 34'],
 coin=['M50 8C18 8 6 36 14 58C24 88 76 88 86 58C94 36 82 8 50 8', 'M50 17C28 17 17 36 22 55C30 79 70 79 78 55C83 36 72 17 50 17', 'M40 36L40 43', 'M60 36L60 43', 'M40 56C45 63 55 63 60 56', 'M14 60L-2 70', 'M86 60L102 46', 'M40 83L36 101L27 101', 'M60 83L64 101L73 101'],
 lever=['M-4 78L118 44', 'M58 62L44 96L74 96L58 62', 'M20 70C-4 66 0 32 22 34C46 36 44 66 20 70', 'M15 46L15 51', 'M29 46L29 51', 'M14 58C18 62 25 62 29 58', 'M104 46C92 44 94 28 104 28C115 28 116 44 104 46', 'M101 33L101 36', 'M108 33L108 36', 'M100 41C103 39 106 39 109 41', 'M96 24L90 14', 'M112 24L118 14'],
 mug=['M16 24L78 24L73 92L21 92L16 24', 'M77 36C102 34 100 72 74 70', 'M36 46L36 53', 'M58 46L58 53', 'M38 68C43 75 52 75 57 68', 'M34 14C29 6 40 2 35 -8', 'M56 14C51 6 62 2 57 -8', 'M34 92L32 104L24 104', 'M60 92L62 104L70 104'],
 bottle=['M40 2L60 2L60 26C74 34 78 44 78 56L78 104L22 104L22 56C22 44 26 34 40 26L40 2', 'M40 12L60 12', 'M22 58L78 58', 'M22 94L78 94', 'M40 66L40 72', 'M60 66L60 72', 'M42 80C46 87 54 87 58 80', 'M22 70L6 60', 'M78 70L94 58'],
 chair=['M20 0L20 106', 'M20 4L68 4L68 54', 'M20 54L84 54L84 66L20 66', 'M76 66L76 106', 'M36 18L36 25', 'M53 18L53 25', 'M37 36C41 42 48 42 52 36', 'M20 30L4 22', 'M84 58L98 48'],
 snail=['M28 76C6 60 16 20 48 20C80 20 86 64 58 70C38 74 30 52 44 44C56 38 66 52 56 58', 'M4 86L90 86C108 86 112 66 104 52', 'M4 86C12 76 20 78 28 76', 'M72 72C84 72 90 64 90 54', 'M92 54L86 36', 'M103 52L110 36', 'M86 36L86 32', 'M110 36L110 32', 'M92 65C95 70 101 69 104 64'],
 pig=['M20 52C18 24 80 20 90 50C94 80 26 84 20 52', 'M21 46L6 44L6 60L22 61', 'M11 50L11 54', 'M32 34L28 18L44 27', 'M32 43L32 49', 'M24 66C30 72 36 71 40 66', 'M52 26L68 26', 'M36 73L36 90L47 90L47 77', 'M66 76L66 90L77 90L77 70', 'M91 52C104 50 102 38 94 42C88 47 100 54 108 46', 'M60 2C51 2 51 19 60 19C69 19 69 2 60 2'],
 calc=['M18 6L82 6L82 94L18 94L18 6', 'M27 15L73 15L73 42L27 42L27 15', 'M41 22L41 28', 'M59 22L59 28', 'M42 36C46 32 54 32 58 36', 'M29 55L37 55', 'M46 55L54 55', 'M63 55L71 55', 'M29 68L37 68', 'M46 68L54 68', 'M63 68L71 68', 'M29 81L37 81', 'M46 81L54 81', 'M63 81L71 81', 'M18 52L2 64', 'M82 52L98 40', 'M36 94L34 108L25 108', 'M64 94L66 108L75 108'],
 mag=['M44 10C18 10 6 34 16 54C28 76 58 76 70 54C80 32 68 10 44 10', 'M66 62L94 96', 'M73 55L101 89', 'M94 96L101 89', 'M22 43C32 28 56 28 66 43C56 58 32 58 22 43', 'M44 35C36 35 36 51 44 51C52 51 52 35 44 35', 'M44 42L44 45', 'M26 24C36 17 52 17 60 24', 'M4 8L-6 0', 'M44 2L44 -8', 'M84 8L94 0'],
 cat=['M20 42L24 14L40 27C46 25 54 25 60 27L76 14L80 42C84 72 66 86 50 86C34 86 16 72 20 42', 'M34 46L34 52', 'M66 46L66 52', 'M47 62L53 62L50 66L47 62', 'M50 66C47 74 40 73 38 69', 'M50 66C53 74 60 73 62 69', 'M16 58L0 54', 'M16 66L0 69', 'M84 58L100 54', 'M84 66L100 69'],
 wallet=['M8 34L88 34L88 92L8 92L8 34', 'M8 34L74 18L78 34', 'M88 54L68 54L68 72L88 72', 'M76 62L76 65', 'M26 54L26 60', 'M48 54L48 60', 'M28 78C33 70 42 70 47 78', 'M106 12C96 -8 82 4 104 15C86 20 94 32 106 18', 'M106 12C116 -8 130 4 108 15C126 20 118 32 106 18', 'M106 8L106 22', 'M88 34L94 28'],
 cone=['M30 52L50 108L70 52', 'M24 50C14 12 86 12 76 50C72 60 64 48 58 54C55 70 47 68 46 54C40 48 30 62 24 50', 'M41 30L41 37', 'M59 30L59 37', 'M43 47C47 41 53 41 57 47', 'M37 70L60 80', 'M64 68L43 86', 'M20 66C15 76 26 76 20 66', 'M82 72C77 82 88 82 82 72', 'M50 20C44 12 52 4 58 8'],
 duck=['M12 60C12 90 76 92 86 62C88 54 92 50 98 44C82 44 72 56 58 54C68 40 60 16 40 16C20 16 18 42 30 50C18 50 12 54 12 60', 'M22 30L2 35L22 42', 'M4 35L20 36', 'M38 29L38 35', 'M42 64C50 76 66 74 70 62', 'M-6 94C4 88 12 100 22 94C32 88 40 100 50 94C60 88 68 100 78 94C88 88 96 98 104 94'],
)
if LESSON == 5: DOO.update(DOO5)


def g_ink(b, i, side=1, edge=0):
    """The rectangles that are inked on the board after step i (0 based)."""
    p0 = max([0] + [j for j in range(i + 1) if b.steps[j].get('pg')])
    R_ = []
    for j in range(p0, i + 1):
        st = b.steps[j]
        if st['tmp'] and j < i: continue
        if j == i and side and 'sd' in st: st = dict(st, s=st['s'] + st['sd']['s'], h=st['h'] + st['sd']['h'])
        for q in boxes(st): R_.append(q[:4])
        for x in st['s'] + st['h']:
            k = x[0]
            if LESSON == 5 and k == 'r' and x[5:7] == ['#fff', '#d3daea']:   # the frame of a claim: the paper inside it is free
                if edge: R_ += [(x[1], x[2] + a_, x[1] + x[3], x[2] + a_) for a_ in (0, x[4])]
                continue
            if k in 'rm' and len(x) > 5 and not (k == 'r' and x[4] < 3): R_.append((x[1], x[2], x[1] + x[3], x[2] + x[4]))
            elif k == 'r': R_.append((x[1], x[2] - 1, x[1] + x[3], x[2] + 2))
            elif k == 'c': R_.append((x[1] - x[3], x[2] - x[4], x[1] + x[3], x[2] + x[4]))
            elif k == 'd':
                P_ = [float(v) for d_ in x[5] for v in re.findall(r'-?[\d.]+', d_)]
                R_.append((x[1] + min(P_[::2]) * x[3], x[2] + min(P_[1::2]) * x[3], x[1] + max(P_[::2]) * x[3], x[2] + max(P_[1::2]) * x[3]))
            elif k in 'la':
                g_ = abs(x[5]) * max(abs(x[3] - x[1]), abs(x[4] - x[2])) * .55 + 6 if k == 'a' else 3
                R_.append((min(x[1], x[3]) - g_, min(x[2], x[4]) - g_, max(x[1], x[3]) + g_, max(x[2], x[4]) + g_))
    return R_


def g_free(R_, w, h, m=9, top=6):
    """The place of a w by h rectangle that is farthest from the ink, inside the drawing area; None if there is no room."""
    best = None
    for y in range(top, int(574 - h), 8):
        for x in range(8, int(872 - w), 10):
            d = min([99] + [max(x - r[2], r[0] - x - w, y - r[3], r[1] - y - h) for r in R_])
            if d >= m and (best is None or min(d, 30) > best[0]): best = (min(d, 30), x, y)
    return best and best[1:]


GAGN = 0
for k_, say_, nm_, t_, *top_ in GAGS:
    b = BD[k_]
    i_ = [i for i, s_ in enumerate(b.steps) if say_ in re.sub('<[^>]+>', '', s_['t'])]
    assert i_, (k_, say_)
    i_ = i_[-1]
    P_ = [float(v) for d_ in DOO[nm_] for v in re.findall(r'-?[\d.]+', d_)]
    x0_, x1_, y0_, y1_ = min(P_[::2]), max(P_[::2]), min(P_[1::2]), max(P_[1::2])
    L_ = t_.split('|')
    for (e_, m_), (z_, s_) in [(q_, r_) for q_ in (((1, 22), (1, 14), (0, 14), (0, 9)) if LESSON == 5 else ((0, 9),)) for r_ in ((17, 1.25), (16.5, 1.05), (16, .9), (15.5, .78), (15, .68))]:
        R_ = g_ink(b, i_, edge=e_)
        W_ = max(tw(l, z_) for l in L_)
        w_, h_ = (x1_ - x0_) * s_, (y1_ - y0_) * s_
        at = g_free(R_, w_ + 18 + W_, max(h_, z_ * 3.6), m_, *top_)
        if at: break
    if not at: print('no room for', k_, i_, nm_); continue
    x, y = at
    H_ = max(h_, z_ * 3.6)
    b.steps[i_]['d'] = [['d', round(x - x0_ * s_, 1), round(y + (H_ - h_) / 2 - y0_ * s_, 1), s_, NAVY, DOO[nm_]]] + [['w', round(x + w_ + 18 + W_, 1), round(y + H_ / 2 + (j - .5) * z_ * 1.8 + z_ * .42, 1), l, z_, GREY, 'r'] for j, l in enumerate(L_)]
    GAGN += 1
print('cartoons', GAGN)
