// Прочитанное открывается и без интернета
const C='svitok-59';
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(['./','index.js','studies.js','chapters.js','pics.js','fonts.css','privacy.html','icon-192.png','fonts/golos-text-cyrillic-wght-normal.woff2','fonts/golos-text-latin-wght-normal.woff2','fonts/ruslan-display-cyrillic-400-normal.woff2','fonts/ruslan-display-latin-400-normal.woff2','fonts/spectral-cyrillic-400-normal.woff2','fonts/spectral-cyrillic-500-normal.woff2','fonts/spectral-cyrillic-600-normal.woff2','fonts/spectral-latin-400-normal.woff2','fonts/spectral-latin-500-normal.woff2','fonts/spectral-latin-600-normal.woff2'])).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('svitok-')&&x!=C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;
 const put=r=>{if(r.ok){const k=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(e.request,k)))}return r};
 e.respondWith(/\/(data|fonts|pics)\//.test(u.pathname)?caches.match(e.request).then(r=>r||fetch(e.request).then(put)):fetch(e.request).then(put).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('./'))))});
