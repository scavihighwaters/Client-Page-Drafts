#!/usr/bin/env python3
"""Builds index.html / light.html / dark.html from src/template.html."""
import os
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.dirname(here)
t = open(os.path.join(here, 'template.html')).read()
crit = [('Value and fit', 9), ('ROI and payback', 9), ('Price vs. budget', 9), ('Fee transparency', 9), ('Contract terms', 9), ('Integration', 8), ('Workflow burden', 8), ('Risk and responsibility', 9)]
rows = []
for i, (l, v) in enumerate(crit):
    y = 144 + i * 42
    rows.append(f'<text x="472" y="{y+10}" style="font-family:\'Familjen Grotesk\',sans-serif;font-size:15px">{l}</text><rect class="i3" x="664" y="{y}" width="144" height="10" rx="5"></rect><rect class="i1 sbar" data-w="{round(144*v/10)}" x="664" y="{y}" width="0" height="10" rx="5"></rect><text class="sval" data-v="{v}" x="818" y="{y+10}" style="font-size:13px">0</text>')
cal = []
for i in range(35):
    d = i - 2
    if 1 <= d <= 31:
        cal.append(f'<text x="{430+(i%7)*60}" y="{160+(i//7)*62}" text-anchor="middle" style="font-size:17px;opacity:.75">{d}</text>')
t = t.replace('[[ROWS]]', '\n'.join(rows)).replace('[[CAL]]', '\n'.join(cal))
# palette after illoca.unseen.co: beige graph paper, cobalt, sand, charcoal, coral
LIGHT = ':root{--paper:#eadfc9;--grid:rgba(66,66,66,.13);--ink:#373737;--mu:#636363;--card:#fdf8f0;--ln:#d2c3a6;--ill:#1549bd;--ill2:#d5cab5;--sheet:#fdf8f0;--coral:#e76051;--on:#fdf8f0;color-scheme:light}'
DARK = 'html[data-theme="dark"]{--paper:#0e1424;--grid:rgba(234,223,201,.06);--ink:#eadfc9;--mu:#a8a092;--card:#151d33;--ln:#2a3555;--ill:#3565dc;--ill2:#1a2440;--sheet:#222d4d;--coral:#f0705f;--on:#fdf8f0;color-scheme:dark}'
def make(default):
    s = t.replace('[[ROOT]]', LIGHT + '\n' + DARK).replace('[[DEFAULT]]', default)
    assert not any(k in s for k in ('[[ROOT', '[[THEME', '[[DEFAULT', '[[ROWS', '[[CAL'))
    return s
light = make('light')
for name in ('index.html', 'light.html'):
    open(os.path.join(out, name), 'w').write(light)
open(os.path.join(out, 'dark.html'), 'w').write(make('dark'))
print('built')
