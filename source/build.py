"""Turns the games in source/ into installable offline apps:
source/game.html becomes the top of this repository, source/underbell.html becomes underbell/.
Run: python3 source/build.py   (needs internet once, to embed the fonts)"""
import re,base64,urllib.request,pathlib,json,hashlib
root=pathlib.Path(__file__).resolve().parents[1]
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read()
def build(src,app,name,short,color,cache):
    s=(root/'source'/src).read_text()
    m=re.search(r'<link rel="stylesheet" href="(https://fonts[^"]+)">',s)
    css=get(m[1].replace('&amp;','&')).decode(); seen={}; faces=[]
    for f in re.findall(r'/\* latin \*/\s*(@font-face \{.*?\})',css,re.S):
        u=re.search(r'url\((.*?)\)',f)[1]
        if u not in seen: seen[u]=base64.b64encode(get(u)).decode()
        faces.append(f.replace(u,'data:font/woff2;base64,'+seen[u]))
    assert faces
    # the two Nunito weights share one variable font file: declare it once
    by={}
    for f in faces: by.setdefault(re.search(r'base64,([^)]*)',f)[1],[]).append(f)
    faces=[re.sub(r'font-weight: \d+',"font-weight: 200 1000",v[0]) if len(v)>1 else v[0] for v in by.values()]
    page=s.replace(m[0],'<style>'+''.join(faces)+'</style>')
    head=f'''<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png"><meta name="theme-color" content="{color}"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="{short}"><meta name="apple-mobile-web-app-status-bar-style" content="black">\n</head>'''
    p=page.replace('</head>',head,1).replace('</body>',"<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js')</script>\n</body>",1)
    (app/'index.html').write_text(p)
    (app/'manifest.webmanifest').write_text(json.dumps({"name":name,"short_name":short,"start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":color,"theme_color":color,"icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":"any"} for n in(192,512)]+[{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},indent=1))
    v=hashlib.sha256(p.encode()).hexdigest()[:10]
    # both games share one site, so each only ever clears caches with its own prefix
    (app/'sw.js').write_text(f"""const V='{cache}{v}',F=['./','index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('{cache}')&&n!==V).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{{if(e.request.method==='GET')e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request)))}});
""")
    print('built',name,v)
build('game.html',root,'The Silent Bell','Silent Bell','#0a171a','silent-bell-')
build('underbell.html',root/'underbell','Underbell','Underbell','#081316','underbell-')
