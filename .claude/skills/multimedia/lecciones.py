#!/usr/bin/env python3
"""Lecciones narradas (lesson.audio). Correr desde la raíz del repo.

  lecciones.py guion <curso>
      Escribe source/<curso>/audio/lecciones.json: el texto a grabar de cada lección,
      una parte por tarjeta. Sale de las tarjetas de lectura y de los casos (con
      respuesta y explicación). NO pisa un guion existente. Revísalo a mano antes de
      grabar: tablas, símbolos, corchetes y montos se dicen distinto a como se leen.
  lecciones.py texto <curso> <lección>
      Imprime el texto listo para ElevenLabs (partes unidas con [long pause]).
  lecciones.py insert <curso> <carpeta-con-mp3>
      Por cada <lección>.mp3: comprime a mono 48 kbps, busca en qué segundo empieza
      cada tarjeta (los silencios largos) y escribe lesson.audio en el JSON.
"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multimedia import MAX_BYTES, clean, dur, jload, mmss, units

def punto(s):
    s = re.sub(r'\s+', ' ', clean(re.sub(r'<br\s*/?>', '. ', s or '')))
    return s if not s or s[-1] in '.!?…:' else s + '.'

def decir(c):
    t = c.get('type')
    if t in ('concept', 'scenario'): return f"{punto(c.get('h'))} {punto(c.get('body'))}".strip()
    if t in ('tip', 'warn'): return f"{punto(c.get('label')).capitalize()} {punto(c.get('body'))}".strip()
    if t == 'quote': return punto(c['body'])
    if t == 'kvtable': return ' '.join([punto(c.get('h'))] + [f'{clean(a)}: {punto(b)}' for a, b in c['rows']]).strip()
    return ''

def pregunta(c):
    k = c['correct'] if isinstance(c['correct'], list) else [c['correct']]
    resp = ' '.join(punto(c['options'][i]) for i in k)
    return f"{punto(c['q'])} [pause] Respuesta: {resp} {punto(c.get('explanation'))}"

def ruta(cid): return f'source/{cid}/audio/lecciones.json'

def cmd_guion(cid):
    if os.path.exists(ruta(cid)): sys.exit(f'Ya existe {ruta(cid)}: edítalo a mano o bórralo')
    out = []
    for _, u, _, d in units(cid):
        for l in d.get('lessons', []):
            caso = l.get('type') == 'scenario'
            if l.get('type') == 'flashcards': continue
            ps = [(i, pregunta(c) if caso and c.get('type') == 'mcq' else decir(c)) for i, c in enumerate(l.get('cards', []))]
            ps = [(i, p) for i, p in ps if p]
            if not ps: continue
            partes = [p for _, p in ps]
            partes[0] = punto(l['title'].replace(' · ', ': ')) + ' ' + partes[0]
            out.append({'id': l['id'], 'unit': u['id'], 'title': l['title'], 'cards': [i for i, _ in ps], 'parts': partes})
    os.makedirs(os.path.dirname(ruta(cid)), exist_ok=True)
    json.dump(out, open(ruta(cid), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f"{len(out)} lecciones · {sum(len(p) for o in out for p in o['parts'])} caracteres → {ruta(cid)}")

def cmd_texto(cid, lid):
    print(' [long pause] '.join(next(o for o in jload(ruta(cid)) if o['id'] == lid)['parts']))

def inicios(partes, mp3):
    """Segundo en que empieza cada parte: elige N-1 silencios en orden, los más largos
    y cercanos a donde tocan según el número de caracteres."""
    total = dur(mp3)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', mp3, '-af', 'silencedetect=noise=-38dB:d=0.45', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    sil = [(float(a), float(b)) for a, b in re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)', e)]
    n = [len(re.sub(r'\[.*?\]', '', p)) + 12 for p in partes]
    dp, suma = {-1: (0, [])}, 0
    for x in n[:-1]:
        suma += x
        toca, nd = total * suma / sum(n), {}
        for j, (t, d) in enumerate(sil):
            prev = [v for k, v in dp.items() if k < j]
            if prev:
                b = min(prev, key=lambda v: v[0])
                nd[j] = (b[0] + abs(t - toca) / total * 60 - min(d, 2.5) * 4, b[1] + [j])
        dp = nd
    return [0] + [round(sil[j][0] - .15, 1) for j in min(dp.values(), key=lambda v: v[0])[1]]

def cmd_insert(cid, carpeta):
    g = {o['id']: o for o in jload(ruta(cid))}
    os.makedirs(f'content/{cid}/assets', exist_ok=True)
    for _, u, f, d in units(cid):
        cambio = False
        for l in d.get('lessons', []):
            mp3 = os.path.join(carpeta, f"{l['id']}.mp3")
            if l['id'] not in g or not os.path.exists(mp3): continue
            o, v = g[l['id']], 1
            while os.path.exists(dst := f"content/{cid}/assets/leccion-{l['id']}-v{v}.mp3"): v += 1
            subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-map_metadata', '-1', '-ac', '1', '-b:a', '48k', dst], check=True)
            if os.path.getsize(dst) > MAX_BYTES: sys.exit(f'ERROR: {dst} pesa más de 1 MB: parte la lección en dos')
            audio = {'src': dst, 'duration': mmss(dur(dst))}
            if None not in o['cards']:
                m = [None] * (max(o['cards']) + 1)
                for c, t in zip(o['cards'], inicios(o['parts'], mp3)): m[c] = t
                audio['marks'] = m
            cards = l.pop('cards', None); l['audio'] = audio
            if cards is not None: l['cards'] = cards
            cambio = True
            print(l['id'], audio['duration'], audio.get('marks', ''), os.path.getsize(dst) // 1024, 'KB')
        if cambio:
            s = json.dumps(d, ensure_ascii=False, indent=2) + '\n'
            s = re.sub(r'"marks": \[[^\]]*\]', lambda x: re.sub(r'\s+', ' ', x.group()).replace('[ ', '[').replace(' ]', ']'), s)
            json.loads(s); open(f, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    a = sys.argv[1:]
    fn = {'guion': (cmd_guion, 1), 'texto': (cmd_texto, 2), 'insert': (cmd_insert, 2)}.get(a[0] if a else '')
    if not fn or len(a) - 1 != fn[1]: sys.exit(__doc__)
    fn[0](*a[1:])
