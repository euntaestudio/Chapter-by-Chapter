// 앱을 수정해서 다시 올릴 때 아래 버전 숫자를 1씩 올려주세요.
const CACHE="chapter-by-chapter-v134";
// 글꼴 파일은 버전이 바뀌어도 그대로라 따로 보관 (업데이트할 때마다 다시 받지 않음)
const FONTS="chapter-by-chapter-fonts";
const SHELL=["./","index.html","manifest.webmanifest","apple-touch-icon.png","icon-192.png","icon-512.png","fonts/lora/lora.css","fonts/gowun-dodum/gowun-dodum.css","fonts/gowun-batang/gowun-batang.css"];
const FSHELL=["fonts/gowun-batang/files/gowun-batang-latin-400-normal.woff2","fonts/gowun-dodum/files/gowun-dodum-korean-400-normal.woff2","fonts/lora/files/lora-latin-400-normal.woff2","fonts/lora/files/lora-latin-500-normal.woff2","fonts/lora/files/lora-latin-600-normal.woff2","fonts/lora/files/lora-latin-700-normal.woff2"];
self.addEventListener("install",e=>{e.waitUntil(Promise.all([
  caches.open(CACHE).then(c=>c.addAll(SHELL.map(u=>new Request(u,{cache:"reload"})))),
  caches.open(FONTS).then(c=>Promise.all(FSHELL.map(u=>c.match(u).then(m=>m||c.add(u)))))
]).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&k!==FONTS).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const put=(n,k,res)=>{if(res&&res.ok){const c=res.clone();return caches.open(n).then(x=>x.put(k,c)).catch(()=>{})}return Promise.resolve()};
self.addEventListener("fetch",e=>{
  const r=e.request;if(r.method!=="GET")return;
  const u=new URL(r.url);if(u.origin!==location.origin)return;
  // 최신 버전 확인 (?t=): 늘 새로 받고, 받은 것을 저장본으로도 씀
  if(u.searchParams.has("t")){e.respondWith(fetch(r).then(res=>{e.waitUntil(Promise.all([put(CACHE,"./",res),put(CACHE,"index.html",res)]));return res}));return}
  // 글꼴·아이콘: 저장본 먼저
  if(/\.woff2$/.test(u.pathname)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{e.waitUntil(put(FONTS,r,res));return res})));return}
  if(/\/fonts\/|\.png$/.test(u.pathname)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{e.waitUntil(put(CACHE,r,res));return res})));return}
  // 앱 파일: 네트워크 먼저 (최신 버전). 1.2초 안에 안 오면 저장본으로 열고, 새 파일은 받아 두었다가 다음에 씀
  const net=fetch(r).then(res=>{e.waitUntil(put(CACHE,r,res));return res});
  const old=()=>caches.match(r).then(m=>m||(r.mode==="navigate"?caches.match("index.html"):undefined));
  e.waitUntil(net.catch(()=>{}));
  e.respondWith(new Promise((ok,no)=>{
    const t=setTimeout(()=>old().then(m=>{if(m)ok(m)}),1200);
    net.then(res=>{clearTimeout(t);ok(res)},x=>{clearTimeout(t);old().then(m=>m?ok(m):no(x))});
  }));
});
