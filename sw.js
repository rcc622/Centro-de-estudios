// Service Worker — Centro de Estudios Randall
// Estrategia:
//   - Assets multimedia (content/*/assets/, imágenes, audio, video, íconos):
//     CACHE-FIRST puro. Una vez bajados, nunca se re-descargan en background
//     (ahorra datos móviles). Si cambia un asset, cambia su nombre de archivo.
//   - Todo lo demás (index.html, JSONs de contenido): stale-while-revalidate.
//     La 2da carga abre instantáneo desde cache; en background refresca por
//     si hay versión nueva. Si offline, sirve lo cacheado.
//
// Cómo invalidar el cache: bumpear CACHE_VERSION (forces purge en activate).
const CACHE_VERSION = 'cer-v2026-12-26b';
// Audios aparte: no se borran al publicar una versión nueva de la app (su
// nombre de archivo ya trae la versión, ej. audio-m1-v2.mp3).
const AUDIO_CACHE = 'cer-audio';

// Lista de assets críticos que se precargan al instalar el SW. La app
// arranca con esto disponible sin red. El resto se cachea on-demand.
// Lazy load: contenido de cursos no-primarios se cachea cuando el usuario
// los abre (no aquí). Solo precacheamos lo del curso primario.
const PRECACHE = [
  './',
  'index.html',
  'manifest.json',
  'icon-192.png',
  'icon-512.png',
  'apple-touch-icon.png',
  'content/courses.json',
  'content/meta-410/meta.json',
  // Starter sprites (uno será visible en cada battle)
  'content/battles/pokemon/25-back.png',
  'content/battles/pokemon/4-back.png',
  'content/battles/pokemon/7-back.png',
  'content/battles/pokemon/1-back.png'
];

// ¿Es un asset inmutable? (multimedia + íconos). Estos se sirven cache-first
// sin revalidación en background.
function isImmutableAsset(pathname){
  if(/\/assets\//.test(pathname)) return true;
  if(/\/content\/battles\//.test(pathname)) return true;
  return /\.(png|jpe?g|webp|gif|svg|ico|m4a|mp3|ogg|wav|mp4|webm|mov)$/i.test(pathname);
}

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE_VERSION).then(cache =>
      // allSettled: no fallar el install si algún asset falla
      Promise.allSettled(PRECACHE.map(url => cache.add(url)))
    )
  );
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(names => Promise.all(
        names.filter(n => n !== CACHE_VERSION && n !== AUDIO_CACHE).map(n => caches.delete(n))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  if(e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if(url.origin !== self.location.origin) return;
  if(/\/assets\/.*\.(mp3|m4a|ogg)$/i.test(url.pathname)){
    e.respondWith(serveAudio(e.request));
    return;
  }
  // Video pide por rangos (206) y la Cache API no guarda respuestas
  // parciales: esas peticiones van directo a la red.
  if(e.request.headers.has('range')) return;

  e.respondWith(
    caches.open(CACHE_VERSION).then(cache =>
      cache.match(e.request).then(cached => {
        // Assets inmutables: cache-first puro, sin re-descarga en background
        if(isImmutableAsset(url.pathname)){
          if(cached) return cached;
          return fetch(e.request).then(resp => {
            if(resp && resp.ok) cache.put(e.request, resp.clone());
            return resp;
          });
        }
        // Resto: stale-while-revalidate
        const networkFetch = fetch(e.request).then(resp => {
          if(resp && resp.ok) cache.put(e.request, resp.clone());
          return resp;
        }).catch(() => cached);

        // Sirve cache primero (instantáneo). Si no hay, espera red.
        return cached || networkFetch;
      })
    )
  );
});

// Audio de los cursos: se baja completo UNA vez, se guarda y de ahí se sirve,
// también sin red. El reproductor pide por rangos, así que la respuesta 206 se
// arma aquí. _bajando evita bajar dos veces el mismo archivo en paralelo.
const _bajando = new Map();
async function audioCompleto(url){
  const cache = await caches.open(AUDIO_CACHE);
  const hit = await cache.match(url);
  if(hit) return hit;
  if(!_bajando.has(url)){
    _bajando.set(url, fetch(url).then(async r => {
      if(r.status === 200) await cache.put(url, r.clone());
      return r;
    }).finally(() => _bajando.delete(url)));
  }
  return (await _bajando.get(url)).clone();
}
async function serveAudio(req){
  const resp = await audioCompleto(req.url);
  const m = /^bytes=(\d+)-(\d*)$/.exec(req.headers.get('range') || '');
  if(!m || resp.status !== 200) return resp;
  const blob = await resp.blob();
  const ini = +m[1], fin = m[2] ? Math.min(+m[2], blob.size - 1) : blob.size - 1;
  if(ini > fin) return new Response(null, {status: 416, headers: {'Content-Range': `bytes */${blob.size}`}});
  return new Response(blob.slice(ini, fin + 1), {status: 206, headers: {
    'Content-Type': resp.headers.get('Content-Type') || 'audio/mpeg',
    'Content-Range': `bytes ${ini}-${fin}/${blob.size}`,
    'Content-Length': String(fin - ini + 1),
    'Accept-Ranges': 'bytes'
  }});
}
