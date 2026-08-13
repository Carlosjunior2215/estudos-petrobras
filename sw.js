/* Cache offline do aplicativo de estudos. Gerado por gerar_app.py. */
const CACHE = "estudos-petrobras-331af96f";
const ARQUIVOS = ["./", "./index.html", "./manifest.json", "./icone-192.png", "./icone-512.png"];

self.addEventListener("install", (ev) => {
  ev.waitUntil(caches.open(CACHE).then((c) => c.addAll(ARQUIVOS)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (ev) => {
  ev.waitUntil(
    caches.keys()
      .then((chaves) => Promise.all(chaves.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (ev) => {
  if (ev.request.method !== "GET") return;
  ev.respondWith(
    caches.match(ev.request).then((resposta) =>
      resposta || fetch(ev.request).then((rede) => {
        const copia = rede.clone();
        caches.open(CACHE).then((c) => c.put(ev.request, copia)).catch(() => {});
        return rede;
      }).catch(() => caches.match("./index.html"))
    )
  );
});
