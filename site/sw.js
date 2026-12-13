// VBE कैटलॉग — ऑफ़लाइन (बना 20261213-301)
const V="vbe-20261213-301",CORE=["./", "index.html", "cart.html", "custom.html", "assets/site.css", "assets/site.js", "data.json", "icon-192.png", "assets/f/mukta-400.woff2", "assets/f/mukta-700.woff2", "assets/f/tiro.woff2", "assets/f/cinzel.woff2", "assets/vbe-tile.svg"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET"||new URL(r.url).origin!==location.origin)return;
const html=r.mode==="navigate"||r.url.endsWith(".html")||r.url.endsWith(".json");
e.respondWith(html?fetch(r).then(x=>{const y=x.clone();caches.open(V).then(c=>c.put(r,y));return x}).catch(()=>caches.match(r).then(x=>x||caches.match("index.html")))
:caches.match(r).then(x=>x||fetch(r).then(y=>{if(y.ok){const z=y.clone();caches.open(V).then(c=>c.put(r,z))}return y})))});
