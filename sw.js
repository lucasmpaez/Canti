// Cache per l'uso senza connessione. Cambia VERSIONE a ogni aggiornamento.
const VERSIONE = 'canti-v104';
const FILES = ['./', './index.html', './canti.txt', './inni/inni.json', './inni/inni-arabo.txt', './inglese.txt', './manifest.webmanifest', './icon-180.png', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSIONE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('canti-') && k !== VERSIONE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin === location.origin) {
    // rete prima, senza la cache HTTP del browser (così gli aggiornamenti arrivano subito), cache se offline
    e.respondWith(fetch(e.request, { cache: 'no-cache' }).then(r => { const cp = r.clone(); caches.open(VERSIONE).then(c => c.put(e.request, cp)); return r; })
      .catch(() => caches.match(e.request).then(r => r || caches.match('./index.html'))));
  } else {
    // font di Google: cache prima
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => { const cp = res.clone(); caches.open(VERSIONE).then(c => c.put(e.request, cp)); return res; })));
  }
});
