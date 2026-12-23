var APP_VERSION = "v20261223-0915";
var CACHE = "business-scraper-" + APP_VERSION;
var FILES = ["./", "./index.html", "./manifest.json", "./icon-192.png", "./icon-512.png", "./data/summary.json"];
self.addEventListener("install", function(e){ self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(function(c){ return Promise.all(FILES.map(function(f){return c.add(f).catch(function(){});})); })); });
self.addEventListener("message", function(e){ if(e.data && e.data.type === "SKIP_WAITING") self.skipWaiting(); });
self.addEventListener("activate", function(e){ e.waitUntil(caches.keys().then(function(keys){ return Promise.all(keys.filter(function(k){return k!==CACHE;}).map(function(k){return caches.delete(k);})); }).then(function(){return self.clients.claim();})); });
self.addEventListener("fetch", function(e){
  if(e.request.method !== "GET") return;
  var url = new URL(e.request.url);
  var fresh = e.request.mode === "navigate" || url.pathname.endsWith("/") || url.pathname.endsWith("/index.html") || url.pathname.endsWith("/data/summary.json") || url.pathname.endsWith("/sw.js");
  if(fresh){
    e.respondWith(fetch(e.request).then(function(res){ var copy=res.clone(); caches.open(CACHE).then(function(c){c.put(e.request,copy);}); return res; }).catch(function(){ return caches.match(e.request).then(function(hit){return hit||caches.match("./index.html");}); }));
    return;
  }
  e.respondWith(caches.match(e.request).then(function(hit){ return hit || fetch(e.request).then(function(res){ var copy=res.clone(); caches.open(CACHE).then(function(c){c.put(e.request,copy);}); return res; }); }));
});
