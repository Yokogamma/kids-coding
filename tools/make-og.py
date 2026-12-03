import asyncio,re,sys
from playwright.async_api import async_playwright
SUB=sys.argv[1]
g=open('robot/index.html',encoding='utf-8').read()
robot=re.search(r'const ROBOT=`(.*?)`;',g,re.S).group(1)
bear=re.search(r'const TOYS=\[\n`.*?`,\n`(.*?)`,',g,re.S).group(1)
icon=lambda k:re.search(k+r':`(.*?)`',g,re.S).group(1).replace('${W}','fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"')
html=f'''<!DOCTYPE html><meta charset="utf-8"><style>
*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;font-family:system-ui,sans-serif;
background:linear-gradient(#bfe3ff 0%,#e6f5ff 72%,#bfe6a8 72%,#a9d98e 100%)}}
svg{{display:block;width:100%;height:100%}}
.ex,.ec,.m2,.m3,.drops{{display:none}}
h1{{position:absolute;left:70px;top:64px;margin:0;font-size:78px;line-height:1.02;letter-spacing:-2px;color:#22303f;font-weight:800}}
p{{position:absolute;left:74px;top:250px;margin:0;font-size:31px;color:#3c4c5c;font-weight:500}}
.cards{{position:absolute;left:72px;top:330px;display:flex;gap:16px}}
.card{{width:96px;height:96px;border-radius:22px;padding:15px;box-shadow:0 7px 0 #0003}}
.tile{{position:absolute;bottom:92px;width:150px;height:54px;border-radius:18px;background:#f4d9a0;box-shadow:inset 0 -10px 0 #dcb872}}
.sun{{position:absolute;top:50px;right:70px;width:110px;height:110px;border-radius:50%;background:#ffe27a;box-shadow:0 0 0 18px #ffe27a55,0 0 0 40px #ffe27a2a}}
.cloud{{position:absolute;width:190px;height:58px;background:#fff;border-radius:50px}}
.cloud::before,.cloud::after{{content:"";position:absolute;background:#fff;border-radius:50%}}
.cloud::before{{width:82px;height:82px;left:30px;top:-38px}}.cloud::after{{width:60px;height:60px;left:98px;top:-25px}}
.robot{{position:absolute;right:250px;bottom:128px;width:300px;height:330px}}
.bar{{position:absolute;right:392px;bottom:428px;width:150px;height:18px;border-radius:9px;transform-origin:100% 50%;transform:rotate(118deg);
background:repeating-linear-gradient(90deg,#5a6478 0 12px,#9aa3b5 12px 24px)}}
.bear{{position:absolute;right:250px;bottom:455px;width:150px;height:150px}}
.pud{{position:absolute;bottom:108px;right:60px;width:150px;height:56px;border-radius:50%;background:radial-gradient(ellipse at 35% 35%,#c9ecff 0 18%,#5bb4f0 60%,#3a93d6 100%);box-shadow:0 4px 0 #2f7fbf}}
</style>
<div class="sun"></div><div class="cloud" style="left:640px;top:120px"></div><div class="cloud" style="left:900px;top:250px;transform:scale(.7)"></div>
<h1>Programming<br>for kids</h1><p>{SUB}</p>
<div class="cards"><div class="card" style="background:#3d8bf2">{icon("fwd")}</div><div class="card" style="background:#f28a2e">{icon("jump")}</div><div class="card" style="background:#9a5fe0">{icon("take")}</div></div>
{"".join(f'<div class="tile" style="right:{60+i*162}px"></div>' for i in range(7))}
<div class="pud"></div>
<div class="bar"></div><div class="bear">{bear}</div>
<div class="robot">{robot}</div>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1200,'height':630}); await pg.set_content(html); await pg.screenshot(path='og.png'); await b.close()
asyncio.run(main())
