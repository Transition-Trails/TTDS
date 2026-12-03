import asyncio, json, math, os, sys
from PIL import Image
from playwright.async_api import async_playwright
sys.path.insert(0, '/home/claude/kit01/render')
from scenes import SHOTS, M  # copy scenes_tk01.py to scenes.py for a new kit

OUT = '/home/claude/kit01/render/shots'
os.makedirs(OUT, exist_ok=True)
MEDIA = '/home/claude/kit01/handoff/media/'
F = 'file:///usr/share/fonts/truetype/google-fonts/'
CSS = f"""@font-face{{font-family:'Poppins';font-weight:400;src:url('{F}Poppins-Regular.ttf')}}
@font-face{{font-family:'Poppins';font-weight:500;src:url('{F}Poppins-Medium.ttf')}}
@font-face{{font-family:'Poppins';font-weight:700;src:url('{F}Poppins-Bold.ttf')}}
@font-face{{font-family:'Open Sans';font-weight:300 800;src:url('{F}ofl/opensans/OpenSans[wdth,wght].ttf')}}
*{{box-sizing:border-box;margin:0}}
body{{width:1920px;height:1080px;overflow:hidden;font-family:'Open Sans';color:#2A2E2C;position:relative}}
.cream{{background:#FBF7F0}}.green{{background:#2F6B3F}}.sky{{background:#EDF5F8}}
.eyebrow{{font-family:'Poppins';font-weight:500;letter-spacing:.14em;font-size:28px;color:#B4552D;text-transform:uppercase}}
.h1{{font-family:'Poppins';font-weight:700;color:#2F6B3F;line-height:1.08}}
.body{{font-size:38px;line-height:1.42;color:#4A4F4D}}
.badge{{background:#B4552D;color:#FBF7F0;font-family:'Poppins';font-weight:700;font-size:30px;padding:10px 22px;border-radius:8px;white-space:nowrap}}
.frame{{position:absolute;background:#fff;border:2px solid #E2E4E1;border-radius:12px;overflow:hidden;box-shadow:0 18px 40px rgba(42,46,44,.16)}}
.wm{{position:absolute;font-family:'Poppins';font-weight:500;font-size:26px}}
"""

def contours(color, op, n=9, seed=0, w=1920):
    paths = []
    for i in range(n):
        y = 120 + i * 105
        d = f"M -50 {y}"
        for x in range(0, w + 200, 160):
            dy = 38 * math.sin((x / 260.0) + i * 0.9 + seed) + 18 * math.sin(x / 97.0 + i)
            d += f" Q {x - 80} {y + dy * 1.4} {x} {y + dy}"
        paths.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="2"/>')
    return f'<svg style="position:absolute;inset:0" width="1920" height="1080">{"".join(paths)}</svg>'

HILLS = '''<svg style="position:absolute;left:0;bottom:0" width="1920" height="420" viewBox="0 0 1920 420">
<path d="M0 260 C 260 170 420 220 640 180 C 900 130 1080 230 1340 170 C 1560 120 1760 190 1920 150 L1920 420 L0 420Z" fill="#7FAFC6" fill-opacity=".35"/>
<path d="M0 320 C 300 250 520 300 760 260 C 1020 215 1220 300 1480 250 C 1680 215 1820 260 1920 240 L1920 420 L0 420Z" fill="#2F6F7E" fill-opacity=".55"/>
<path d="M0 370 C 260 330 560 365 860 340 C 1140 318 1400 372 1660 345 C 1800 332 1880 345 1920 340 L1920 420 L0 420Z" fill="#2F6B3F"/></svg>'''

def trail(done, total, top, x0, x1, light=False, r=(9, 13), sw=3):
    pts = [x0 + (x1 - x0) * i / (total - 1) for i in range(total)]
    line = '#FBF7F0' if light else '#2F6F7E'
    dots = ''.join(
        f'<circle cx="{p:.1f}" cy="20" r="{r[1] if i == done - 1 else r[0]}" fill="{"#B4552D" if i < done else "#FBF7F0"}" '
        f'stroke="{"#B4552D" if i < done else line}" stroke-width="{sw}"/>' for i, p in enumerate(pts))
    return (f'<svg style="position:absolute;left:0;top:{top}px" width="1920" height="40">'
            f'<line x1="{x0}" y1="20" x2="{x1}" y2="20" stroke="{line}" stroke-width="3" stroke-dasharray="10 10" stroke-opacity=".8"/>'
            f'<line x1="{x0}" y1="20" x2="{pts[done-1]:.1f}" y2="20" stroke="#B4552D" stroke-width="4"/>{dots}</svg>')

BEATS = ['Welcome', 'Plan', 'Build', 'Test', 'When it breaks', 'Prove it', 'Milestone']

def fit(iw, ih, bw, bh):
    s = min(bw / iw, bh / ih)
    return iw * s, ih * s

def img_size(name):
    return Image.open(MEDIA + name).size

from PIL import ImageChops
def auto_crop(name):
    im = Image.open(MEDIA + name)
    if name.endswith('.jpg') or 'page_' in name:
        return None
    rgb = im.convert('RGB')
    d = ImageChops.difference(rgb, Image.new('RGB', im.size, (255, 255, 255))).convert('L').point(lambda v: 255 if v > 12 else 0).getbbox()
    if not d:
        return None
    w, h = d[2] - d[0], d[3] - d[1]
    if w * h > 0.6 * im.size[0] * im.size[1]:
        return None
    pad = 14
    x0, y0 = max(0, d[0] - pad), max(0, d[1] - pad)
    return (x0, y0, min(im.size[0], d[2] + pad) - x0, min(im.size[1], d[3] + pad) - y0)

def penny_block(name, x, y, w, h):
    if name.endswith('.png'):  # transparent cut-out
        return f'<img src="{M}{name}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:contain;object-position:bottom center">'
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:16px;overflow:hidden;'
            f'border:8px solid #FBF7F0;box-shadow:0 14px 34px rgba(42,46,44,.20)"><img src="{M}{name}" style="width:100%;height:100%;object-fit:cover"></div>')

def cropped(name, crop, bx, by, bw, bh):
    """Place an image (optionally cropped, px box) contain-fit in a box; returns html and rect."""
    iw, ih = img_size(name)
    crop = crop or auto_crop(name)
    cx, cy, cw, ch = crop if crop else (0, 0, iw, ih)
    w, h = fit(cw, ch, bw, bh)
    if 'page_' not in name and w / cw > 1.6:
        w, h = cw * 1.6, ch * 1.6
    s = w / cw
    x = bx + (bw - w) / 2
    y = by + (bh - h) / 2
    html = (f'<div class=frame style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px">'
            f'<img src="{M}{name}" style="position:absolute;left:{-cx*s:.1f}px;top:{-cy*s:.1f}px;width:{iw*s:.1f}px;height:{ih*s:.1f}px"></div>')
    return html, (x, y, w, h)

def L_intro(s):
    return f"""<body class=cream>{contours('#7FAFC6', .35)}{HILLS}
<div style="position:absolute;left:96px;top:190px;width:1000px">
<div class=eyebrow>Trail Kit 01 · Einstein Activity Capture</div>
<div class=h1 style="font-size:124px;margin-top:22px">Build With Me</div>
<div class=body style="font-size:42px;margin-top:22px">Turn it on, test it, and prove it works.</div>
<div style="display:inline-block;margin-top:34px;background:#FFFFFF;border:2px solid #E2E4E1;border-radius:10px;padding:12px 22px;font-size:28px;font-weight:600;color:#2F6F7E">Pause after each step, or play at 0.75x.</div></div>
<div style="position:absolute;right:120px;top:120px;width:560px;height:560px;border-radius:50%;background:#EDF5F8;border:10px solid #FBF7F0;box-shadow:0 12px 28px rgba(42,46,44,.18);overflow:hidden">
<img src="{M}Penny_Welcoming_Portrait_1024.png" style="width:100%;height:100%;object-fit:cover"></div>
<div class=wm style="right:96px;top:44px;color:#2F6B3F">Transition Trails</div></body>"""

def L_beat(s):
    n = s['n']
    names = ' · '.join(f'<b style="color:#F0B496">{b}</b>' if i == n - 1 else b for i, b in enumerate(BEATS))
    return f"""<body class=green>{contours('#FBF7F0', .10, seed=n)}
{trail(n, 7, 96, 96, 1824, light=True)}
<div style="position:absolute;left:96px;top:150px;font-family:Poppins;font-weight:500;font-size:22px;color:#FBF7F0;opacity:.85">{names}</div>
<div style="position:absolute;left:96px;top:300px;width:820px">
<div class=eyebrow style="color:#F0B496">Beat {n} of 7</div>
<div style="font-family:Poppins;font-weight:700;font-size:{120 if len(s['title']) > 9 else 150}px;line-height:1.02;color:#FBF7F0;margin-top:14px">{s['title']}</div>
<div style="font-size:38px;color:#FBF7F0;opacity:.94;margin-top:26px;line-height:1.4">{s['line']}</div></div>
{penny_block(s['penny'], 980, 250, 844, 475)}
<div class=wm style="right:96px;top:150px;color:#FBF7F0;opacity:.85">Transition Trails</div></body>"""

def L_classic(s):
    return f"""<body class=green>{contours('#FBF7F0', .10, seed=8)}
<div style="position:absolute;left:160px;right:160px;top:0;height:880px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<div style="width:90px;height:8px;border-radius:4px;background:#B4552D;margin-bottom:34px"></div>
<div style="font-family:Poppins;font-weight:700;font-size:96px;line-height:1.1;color:#FBF7F0">{s['title']}</div>
<div style="font-size:42px;color:#FBF7F0;opacity:.94;margin-top:30px;line-height:1.42;max-width:1300px">{s['text']}</div></div>
<div class=wm style="right:96px;top:44px;color:#FBF7F0;opacity:.85">Transition Trails</div></body>"""

def L_guide(s):
    body = (f'<div class=body style="margin-top:28px">{s["text"]}</div>' if s.get('text') else
            '<div style="margin-top:30px">' + ''.join(
                f'<div style="display:flex;align-items:center;gap:22px;margin:18px 0;font-size:40px;color:#2A2E2C">'
                f'<span style="width:46px;height:46px;border-radius:50%;background:#2F6B3F;color:#FBF7F0;font-family:Poppins;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center">{i+1}</span>{b}</div>'
                for i, b in enumerate(s['bullets'])) + '</div>')
    cut = s['penny'].endswith('.png')
    pen = penny_block(s['penny'], 1140, 150, 700, 730) if cut else penny_block(s['penny'], 1000, 210, 824, 464)
    width = 960 if cut else 840
    return f"""<body class=cream>{contours('#7FAFC6', .30, seed=3)}
<div style="position:absolute;left:96px;top:0;height:880px;width:{width}px;display:flex;flex-direction:column;justify-content:center">
<div style="width:90px;height:8px;border-radius:4px;background:#B4552D;margin-bottom:30px"></div>
<div class=h1 style="font-size:{64 if len(s['heading']) > 30 else 76}px">{s['heading']}</div>{body}</div>
{pen}
<div class=wm style="right:96px;top:44px;color:#2F6B3F">Transition Trails</div></body>"""

def L_side(s):
    html, _ = cropped(s['img'], s.get('crop'), 800, 120, 1024, 760)
    return f"""<body class=cream>{contours('#7FAFC6', .30, seed=5)}
<div style="position:absolute;left:96px;top:0;height:880px;width:640px;display:flex;flex-direction:column;justify-content:center">
<div class=eyebrow>{s['eyebrow']}</div>
<div class=h1 style="font-size:72px;margin-top:16px">{s['heading']}</div>
<div class=body style="margin-top:26px;font-size:36px">{s['text']}</div></div>
{html}
<div class=wm style="left:96px;top:44px;color:#2F6B3F">Transition Trails</div></body>"""

def header(s):
    sec, k, tot = s['prog']
    return f"""<div style="position:absolute;left:0;right:0;top:0;height:128px;background:#2F6F7E"></div>
<div style="position:absolute;left:96px;top:0;height:128px;display:flex;align-items:center;gap:26px"><span class=badge>{s['badge']}</span>
<span style="font-family:Poppins;font-weight:500;font-size:40px;color:#FBF7F0">{s['title']}</span></div>
<div style="position:absolute;right:96px;top:26px;font-family:Poppins;font-weight:500;font-size:26px;color:#FBF7F0;text-align:right">{sec} · {k} of {tot}</div>
{trail(k, tot, 66, 1824 - (22 * tot), 1824, light=True, r=(5, 8), sw=2)}"""

def L_step(s):
    if s.get('clip'):
        w, h = fit(1920, 1028, 1728, 724)
        x, y = 96 + (1728 - w) / 2, 152 + (724 - h) / 2
        frame = f'<div class=frame style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;background:#000"></div>'
        s['_rect'] = (round(x), round(y), round(w), round(h))
    else:
        frame, _ = cropped(s['img'], s.get('crop'), 96, 152, 1728, 724)
    return f"""<body class=sky>{contours('#7FAFC6', .30, seed=4)}{header(s)}{frame}</body>"""

def L_kit(s):
    pw, ph = 1632, 2112
    th = 760; tw = th * pw / ph
    tx, ty = 96, 110
    cx, cy, cw, ch = s['crop']
    hl = (f'<div style="position:absolute;left:{tx + cx*tw:.0f}px;top:{ty + cy*th:.0f}px;width:{cw*tw:.0f}px;height:{ch*th:.0f}px;'
          f'border:5px solid #B4552D;border-radius:6px;background:rgba(180,85,45,.08)"></div>')
    zoom, _ = cropped(s['page'], (cx*pw, cy*ph, cw*pw, ch*ph), 760, 330, 1064, 550)
    return f"""<body class=cream>{contours('#7FAFC6', .28, seed=7)}
<div class=frame style="left:{tx}px;top:{ty}px;width:{tw:.0f}px;height:{th}px"><img src="{M}{s['page']}" style="width:100%;height:100%"></div>{hl}
<div style="position:absolute;left:760px;top:110px;width:1064px">
<div class=eyebrow>{s['section']} · {s['label']}</div>
<div class=h1 style="font-size:64px;margin-top:14px">{s['title']}</div></div>
{zoom}
<div class=wm style="right:96px;top:44px;color:#2F6B3F">Transition Trails</div></body>"""

def L_outro(s):
    return f"""<body class=cream>{contours('#7FAFC6', .35, seed=6)}{HILLS}
<div style="position:absolute;left:96px;top:150px;width:1060px">
<div class=eyebrow>You planned it, built it and proved it</div>
<div class=h1 style="font-size:96px;margin-top:22px">Your kit page<br>has everything</div>
<div style="display:flex;align-items:center;gap:36px;margin-top:40px">
<div style="background:#F5A623;color:#2A2E2C;font-family:Poppins;font-weight:700;font-size:40px;padding:22px 44px;border-radius:10px;box-shadow:0 2px 8px rgba(245,166,35,.35)">Open your kit page</div>
<div style="width:150px;height:150px;border:4px dashed #2F6F7E;border-radius:10px;background:#fff;display:flex;align-items:center;justify-content:center;text-align:center;font-family:Poppins;font-weight:700;font-size:22px;color:#2F6F7E">[KIT PAGE<br>QR]</div></div>
<div style="margin-top:22px;font-family:Poppins;font-weight:500;font-size:32px;color:#2F6F7E">[KIT PAGE URL]</div></div>
<img src="{M}Penny_Celebrating_1024.png" style="position:absolute;right:110px;top:110px;height:740px">
<div class=wm style="right:96px;top:44px;color:#2F6B3F">Transition Trails</div></body>"""

LAYOUTS = dict(intro=L_intro, beat=L_beat, classic=L_classic, guide=L_guide, side=L_side, step=L_step, kit=L_kit, outro=L_outro)

async def main(only=None):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        for i, s in enumerate(SHOTS):
            if only and s['scene'] not in only:
                continue
            html = f"<html><head><style>{CSS}</style></head>{LAYOUTS[s['layout']](s)}</html>"
            path = f'{OUT}/tmp.html'
            open(path, 'w').write(html)
            await pg.goto('file://' + path)
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(150)
            s['png'] = f'{OUT}/{i:03d}_{s["scene"]}.png'
            await pg.screenshot(path=s['png'])
        await b.close()
    json.dump(SHOTS, open(f'{OUT}/shots.json', 'w'), indent=1)

asyncio.run(main(sys.argv[1:] or None))
