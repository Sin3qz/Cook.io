// Seite: erst Netz (Updates sofort), offline aus dem Speicher. Rest: Speicher zuerst, im Hintergrund aktualisieren.
const CACHE = 'vorrat-v2';
const CORE = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.open(CACHE).then(async c => {
    const hit = await c.match(e.request, { ignoreSearch: true });
    if (e.request.mode === 'navigate') {
      try { const r = await Promise.race([fetch(e.request), new Promise((_, no) => setTimeout(no, 4000))]); if (r.ok) c.put(e.request, r.clone()); return r; }
      catch (_) { return hit || c.match('./index.html'); }
    }
    const net = fetch(e.request).then(r => { if (r && (r.ok || r.type === 'opaque')) c.put(e.request, r.clone()); return r; }).catch(() => hit);
    return hit || net;
  }));
});
