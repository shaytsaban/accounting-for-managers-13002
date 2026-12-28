# Executed after frame.py and xl.py in the lessons that have pencil boards (5, 6).
# the text of every question, kept for its pencil board (pen.py), so that the board and the slide always show the same data
REC, DTR = {}, {}
_PQ0, _XQ0, _LQ0, _DT0 = PQ, XQ, LIVEQ, DT


def PQ(key, title, stem, claims, opts, a, *r, **k):
    REC['h-' + key] = dict(t=title, story=stem, claims=claims, opts=opts, a=a, ask=k.get('ask'))
    return _PQ0(key, title, stem, claims, opts, a, *r, **k)


def XQ(key, title, kind, story, asks, slides, data='', **k):
    REC['x-' + key] = dict(t=title, story=story, asks=asks, data=data)
    return _XQ0(key, title, kind, story, asks, slides, data=data, **k)


def LIVEQ(sid, title, kind, story, asks, data, cfg, **k):
    REC.setdefault(sid, dict(t=title, story=story, asks=asks, data=data))
    return _LQ0(sid, title, kind, story, asks, data, cfg, **k)


def DT(head, rows, cls=''):
    h = _DT0(head, rows, cls)
    DTR[h] = (head, rows)
    return h
