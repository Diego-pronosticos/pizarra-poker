/* Modo sin conexión: primero la red (para tener siempre la última versión) y, sin red, la copia guardada. */
const VERSION = 'poker-v1';
const SHELL = ['./', './index.html', './manifest.webmanifest', './icons/icono-192.png', './icons/icono-512.png', './icons/icono-apple-180.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith((async () => {
    const cache = await caches.open(VERSION);
    try {
      const res = await fetch(e.request);
      if (res && res.ok && new URL(e.request.url).origin === location.origin) cache.put(e.request, res.clone());
      return res;
    } catch (err) {
      const hit = await cache.match(e.request, { ignoreSearch: true });
      if (hit) return hit;
      if (e.request.mode === 'navigate') { const s = await cache.match('./index.html'); if (s) return s; }
      throw err;
    }
  })());
});
