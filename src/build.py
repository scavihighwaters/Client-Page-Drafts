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
LIGHT = ':root{--paper:#eee9df;--grid:rgba(28,27,24,.07);--ink:#1c1b18;--mu:#5c5850;--card:#fbf9f5;--ln:#d3ccbf;--ill:#0e6b5c;--ill2:#cfe2d9;--sheet:#f8f5ef;--coral:#d4452a;--on:#ffffff;color-scheme:light}'
DARK = ':root{--paper:#0f1412;--grid:rgba(238,233,223,.05);--ink:#ece7dc;--mu:#a7a196;--card:#171d1a;--ln:#2c3530;--ill:#2fbf98;--ill2:#16302a;--sheet:#1f2824;--coral:#ff7051;--on:#0f1412;color-scheme:dark}'
def make(root, href, label):
    s = t.replace('[[ROOT]]', root).replace('[[THEME_HREF]]', href).replace('[[THEME_LABEL]]', label)
    assert not any(k in s for k in ('[[ROOT', '[[THEME', '[[ROWS', '[[CAL'))
    return s
light = make(LIGHT, 'dark.html', 'Dark theme')
for name in ('index.html', 'light.html'):
    open(os.path.join(out, name), 'w').write(light)
open(os.path.join(out, 'dark.html'), 'w').write(make(DARK, 'index.html', 'Light theme'))
print('built')
