#!/usr/bin/env python3
"""Izvlači hrvatske tekstove iz index.html (tekst unutar elemenata s klasom „hr” + naslov, opis, alt, aria-label, placeholder
izvan engleskih blokova) → lista (početak, kraj, tekst) u izvornom HTML-u. Koristi ga prevedi.py."""
import re, sys
from html.parser import HTMLParser
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}
ATTRS = {'alt','aria-label','placeholder','title','content'}
class P(HTMLParser):
    def __init__(s, src):
        super().__init__(convert_charrefs=False); s.src = src; s.stack = []; s.out = []
        s.lines = [0]; [s.lines.append(m.end()) for m in re.finditer('\n', src)]
    def off(s): l, c = s.getpos(); return s.lines[l-1] + c
    def flags(s):
        hr = any('hr' in c for _, c in s.stack); en = any('en' in c for _, c in s.stack)
        skip = any(t in ('script','style') for t, _ in s.stack)
        return hr, en, skip
    def handle_starttag(s, tag, attrs):
        cls = set((dict(attrs).get('class') or '').split()); o = s.off(); raw = s.get_starttag_text()
        hr, en, skip = s.flags()
        if not en and not ('en' in cls) and not skip:
            a = dict(attrs)
            for k in ATTRS:
                v = a.get(k)
                if not v or not re.search('[A-Za-zČčĆćŠšŽžĐđ]{2}', v): continue
                if tag == 'meta' and not (a.get('name') in ('description',) or a.get('property') in ('og:title','og:description','og:image:alt') or a.get('name') in ('twitter:title','twitter:description')): continue
                if k == 'title' and tag != 'abbr': continue
                m = re.search(r'\s%s="([^"]*)"' % re.escape(k), raw)
                if m: s.out.append((o + m.start(1), o + m.end(1), m.group(1), 'attr'))
        if tag not in VOID: s.stack.append((tag, cls))
    def handle_startendtag(s, tag, attrs): s.handle_starttag(tag, attrs); s.stack.pop() if tag not in VOID else None
    def handle_endtag(s, tag):
        for i in range(len(s.stack) - 1, -1, -1):
            if s.stack[i][0] == tag: del s.stack[i:]; break
    def handle_data(s, d):
        hr, en, skip = s.flags(); o = s.off()
        intitle = any(t == 'title' for t, _ in s.stack)
        if skip or en or not (hr or intitle) or not d.strip(): return
        if not re.search('[A-Za-zČčĆćŠšŽžĐđ0-9€]', d): return
        a = len(d) - len(d.lstrip()); b = len(d.rstrip())
        s.out.append((o + a, o + b, d[a:b], 'text'))
    def handle_entityref(s, name): pass
    def handle_charref(s, name): pass
def segments(src):
    p = P(src); p.feed(src); p.close(); return p.out
if __name__ == '__main__':
    src = open(sys.argv[1], encoding='utf-8').read()
    for a, b, t, k in segments(src): print(f'{k}\t{t}')
