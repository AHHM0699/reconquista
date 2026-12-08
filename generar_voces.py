# Genera los audios de los diálogos con las voces en español de macOS (say).
# Uso: python3 generar_voces.py   (desde la carpeta del juego)
import re, json, subprocess, os
s = open('index.html', encoding='utf-8').read()
def lits(t): return re.findall(r"'((?:[^'\\]|\\.)*)'", t)
def vh(t):
    h = 5381
    for c in t: h = (h * 33 + ord(c)) & 0xffffffff
    return format(h, 'x')
q = s[s.index('const QUIPS = {'):s.index('const BOSSQ')]
groups = dict(re.findall(r"(\w+): \[(.*?)\]", q, re.S))
P, E, B = set(), set(), set()
for k in ['kill', 'oil', 'saus', 'bone', 'hurt', 'retort', 'cry']: P |= set(lits(groups[k]))
E |= set(lits(groups['enemy'])) | set(lits(groups['taunt']))
B |= set(lits(groups['taunt']))
b = s[s.index('const BOSSQ'):s.index('};', s.index('const BOSSQ'))]
B |= set(lits(b.split('=', 1)[1]))
for m in re.finditer(r"quip\(([^;]*)", s):
    call = m.group(1); ls = [x for x in lits(call) if x.startswith(('¡', '¿'))]
    if call.startswith("'pla'"): P |= set(ls)
    elif 'boss' in call.split(',')[0]: B |= set(ls)
    else: E |= set(ls)
P |= set(re.findall(r'"cry": "(.*?)"', s))
VOICES = {'p': ('Reed (Español (España))', 185), 'e': ('Rocko (Español (España))', 190), 'b': ('Grandpa (Español (España))', 170)}
keys = []
for spk, texts in (('p', P), ('e', E), ('b', B)):
    v, rate = VOICES[spk]
    for t in sorted(texts):
        k = spk + vh(t); keys.append(k); out = f'voz/{k}.m4a'
        if not os.path.exists(out):
            subprocess.run(['say', '-v', v, '-r', str(rate), '-o', out, '--file-format=m4af', '--data-format=aac', '--bit-rate=32000', t], check=True)
json.dump(sorted(keys), open('voz/lista.json', 'w'))
print(len(P), 'jugador,', len(E), 'enemigos,', len(B), 'jefes →', len(keys), 'audios')
