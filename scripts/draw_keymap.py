#!/usr/bin/env python3
"""Gera docs/images/keymap.svg a partir de config/totem.keymap e dos arquivos que ele inclui.

Uso: python3 scripts/draw_keymap.py
Teclas e combos vêm do keymap. Os títulos e as instruções das layers ficam em `sec`.
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
km = re.sub(r'^#include "(.+?)"', lambda m: (ROOT / 'config' / m[1]).read_text(),
            (ROOT / 'config/totem.keymap').read_text(), flags=re.M)
km = re.sub(r'//[^\n]*', '', km)
layout = (ROOT / 'config/boards/shields/totem/totem-layouts.dtsi').read_text()
A = [[int(v.strip('()')) for v in m[1].split()] for m in re.finditer(r'key_physical_attrs\s+([^>]+)>', layout)]
assert len(A) == 38
L={}
for m in re.finditer(r'(\w+_layer) \{[^{}]*?bindings\s*=\s*<(.*?)>;',km,re.S):
    L[m[1]]=[' '.join(('&'+t).split()) for t in m[2].split('&') if t.strip()]
for n,k in L.items(): assert len(k)==38,(n,len(k))
if L['mac_layer'] != L['linux_layer']:
    raise SystemExit('As layers MAC e LINUX ficaram diferentes: desenhe as duas em `sec`')
S=dict(SEMI=';',COMMA=',',DOT='.',FSLH='/',SQT="'",TAB='Tab',ESC='Esc',SPACE='Espaço',RET='Enter',BSPC='Bksp',DEL='Del',EXCL='!',DQT='"',AT='@',HASH='#',DLLR='$',PRCNT='%',CARET='^',AMPS='&',KP_MULTIPLY='*',LPAR='(',RPAR=')',GRAVE='`',TILDE='~',MINUS='-',EQUAL='=',LBKT='[',RBKT=']',BSLH='\\',UNDER='_',PLUS='+',LBRC='{',RBRC='}',PIPE='|',LEFT='←',DOWN='↓',UP='↑',RIGHT='→',HOME='Home',END='End',PG_DN='PgDn',PG_UP='PgUp',LGUI='Super',RGUI='Super',LALT='Alt',RALT='AltGr',LCTRL='Ctrl',RCTRL='Ctrl',LSHFT='Shift',RSHFT='Shift')
S.update({f'N{i}':str(i) for i in range(10)})
LY={'NAVIGATION':('NAV','nav'),'NUM_LAYER':('NUM','num'),'SYMBOL':('SÍMB','sym')}
SP={'&tog DOTA':('Dota','alterna'),'&tog TIRO':('Tiro','alterna'),'&mo NUM_LAYER':('NUM','segure'),'&mo TIRO_EXTRA':('Extra','segure'),'&switch_to_mac':('Mac','layer'),'&switch_to_linux':('Linux','layer'),'&switch_to_ipad':('iPad','layer'),'&bootloader':('Boot','dir. só'),'&studio_unlock':('Studio','destrava'),'&bt BT_CLR':('BT','limpar'),'&bt BT_SEL 3':('BT 4',''),'&bt BT_SEL 4':('BT 5','inativo')}
def lab(b):
    p=b.split()
    if b=='&trans': return None
    if b in SP: return (*SP[b],'sys')
    if p[0]=='&kp': return (S.get(p[1],p[1]),'','')
    if p[0] in('&hml','&hmr'): return (S.get(p[2],p[2]),S[p[1]],'mod')
    if p[0]=='&lt_thumb': return (S[p[2]],LY[p[1]][0],LY[p[1]][1])
    raise SystemExit(f'Sem legenda para {b}: adicione em S ou SP')
def board(name,held={},ghost=False):
    o=[]
    for i,(b,(w,h,x,y,r,rx,ry)) in enumerate(zip(L[name],A)):
        t=f' transform="rotate({r/100} {rx} {ry})"' if r else ''
        l=lab(b); c=l[2] if l else 'tr'
        if i in held: l=(held[i][0],'segure',''); c=held[i][1]+' held'
        o.append(f'<g{t} class="k {c}"><rect x="{x+4}" y="{y+4}" width="{w-8}" height="{h-8}" rx="14"/>')
        if l:
            cx=x+w/2; s=html.escape(l[0]); fs=36 if len(l[0])<3 else 27 if len(l[0])<5 else 23
            o.append(f'<text x="{cx}" y="{y+h/2+(-2 if l[1] else 11)}" font-size="{fs}">{s}</text>')
            if l[1]: o.append(f'<text class="h" x="{cx}" y="{y+80}" font-size="21">{html.escape(l[1])}</text>')
        o.append('</g>')
    return ''.join(o)
sec=[('Base: Mac e Linux','As duas são iguais.|A segunda linha é o que a tecla faz ao segurar (Super é o Cmd no Mac).|Nas outras layers, tecla tracejada mantém a função da layer de baixo.','mac_layer',{}),
('Números','Segure Tab (polegar esquerdo interno).','num_layer',{34:('Tab','num')}),
('Símbolos','Segure Bksp (polegar direito central).','symbol_layer',{36:('Bksp','sym')}),
('Navegação','Segure Espaço (polegar esquerdo central).','navigation_layer',{33:('Espaço','nav')}),
('Ajustes','Segure Tab e depois Bksp, nessa ordem.','adjust_layer',{34:('Tab','num'),36:('Bksp','sym')}),
('Dota','Liga e desliga com Esc + Del dos polegares (a partir da layer Linux) ou em Ajustes.|O polegar esquerdo interno abre a layer Números.','dota_layer',{}),
('Tiro: CS e ARC Raiders','Liga e desliga com Esc + Enter dos polegares (a partir da layer Linux) ou em Ajustes.','tiro_layer',{}),
('Tiro, extra','Segure o polegar esquerdo interno dentro de Tiro.|Tecla tracejada mantém a função de Tiro.','tiro_extra_layer',{34:('Extra','sys')})]
ACT = {'&kp LA(SPACE)': 'Spotlight / Alt+Espaço', '&kp LG(SPACE)': 'Spotlight / Alt+Espaço', '&sk LSHFT': 'Shift na próxima letra',
            '&caps_word': 'Caps Word', '&linux_app_sw': 'Trocar de app (segure)', '&mac_app_sw': 'Trocar de app (segure)'}
POS = {k: int(v) for k, v in re.findall(r'#define\s+([LR][TMBH]\d)\s+(\d+)', km)}


def combos():
    """Combos das layers base; marca os que existem em um só sistema."""
    found = {}
    props = []
    for args in re.findall(r'^\s*COMBO_MAC_LINUX\((.*)\)\s*$', km, re.M):
        _, keys, mac, linux = (a.strip() for a in args.split(','))
        props += [{'key-positions': keys, 'bindings': mac, 'layers': 'MAC'},
                  {'key-positions': keys, 'bindings': linux, 'layers': 'LINUX'}]
    for body in re.findall(r'combo_\w+\s*\{(.*?)\}', km, re.S):
        props.append({k: ' '.join(v.split()) for k, v in re.findall(r'([\w-]+)\s*=\s*<(.*?)>;', body, re.S)})
    for prop in props:
        keys = sorted(POS[k] if k in POS else int(k) for k in prop['key-positions'].split())
        layers = prop.get('layers', 'MAC LINUX').split()
        if {'DOTA', 'TIRO'} & set(layers):
            continue  # descritos nas seções Dota e Tiro
        name = ' + '.join(lab(L['linux_layer'][k])[0] for k in keys) + (' (polegares)' if min(keys) >= 32 else '')
        action = ACT.get(prop['bindings'], prop['bindings'].removeprefix('&kp '))
        found.setdefault((name, action), set()).update(layers)
    return [(html.escape(n), html.escape(a) + ('' if {'MAC', 'LINUX'} <= ls else ' (Mac)' if 'MAC' in ls else ' (Linux)'))
            for (n, a), ls in found.items()]


C = combos()

CSS = """text{fill:#1f2328;font-family:system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-weight:500}
.k text{text-anchor:middle}.t{font-size:38px;font-weight:600}.d{font-size:25px;fill:#59636e}
rect{fill:#f3f4f6;stroke:#d1d9e0;stroke-width:2}line{stroke:#d1d9e0;stroke-width:2}
.tr rect{fill:none;stroke:#818b98;stroke-dasharray:7 7;opacity:.6}
.mod{--c:#2563eb}.nav{--c:#0d9488}.num{--c:#b45309}.sym{--c:#7c3aed}.sys{--c:#dc2626}
.mod rect,.nav rect,.num rect,.sym rect,.sys rect{stroke:var(--c);stroke-width:3;fill:var(--c);fill-opacity:.1}
.k.held rect{stroke-width:6;fill-opacity:.28}
@media (prefers-color-scheme:dark){text{fill:#f0f6fc}.d{fill:#9198a1}rect{fill:#1c2128;stroke:#3d444d}line{stroke:#3d444d}
.mod{--c:#60a5fa}.nav{--c:#2dd4bf}.num{--c:#fbbf24}.sym{--c:#c084fc}.sys{--c:#f87171}}"""
out, y = [], 0
for t, d, n, h in sec:
    out.append(f'<text class="t" x="0" y="{y+40}">{html.escape(t)}</text>')
    for i, line in enumerate(d.split('|')):
        out.append(f'<text class="d" x="0" y="{y+80+i*34}">{html.escape(line)}</text>')
    top = y + 110 + 34 * d.count('|')
    out.append(f'<g transform="translate(0 {top})">{board(n, h)}</g>')
    y = top + 620
out.append(f'<text class="t" x="0" y="{y+40}">Combos</text>')
out.append(f'<text class="d" x="0" y="{y+80}">Aperte as teclas juntas, na layer base.</text>')
y += 110
for i, (k, v) in enumerate(C):
    x, yy = (i % 2) * 775, y + (i // 2) * 56
    out.append(f'<text x="{x}" y="{yy+34}" font-size="25" style="font-weight:600">{k}</text>'
               f'<text x="{x+735}" y="{yy+34}" font-size="25" text-anchor="end">{v}</text>'
               f'<line x1="{x}" x2="{x+735}" y1="{yy+52}" y2="{yy+52}"/>')
y += (len(C) + 1) // 2 * 56
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1550" height="{y+30}" viewBox="-20 -10 1550 {y+30}">'
       f'<title>Layers e combos do Totem</title><style>{CSS}</style>' + '\n'.join(out) + '</svg>\n')
(ROOT / 'docs/images/keymap.svg').write_text(svg)
