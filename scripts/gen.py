"""Gera os painéis SVG (tema vampírico) do README de Gbrcamilo."""
import datetime as dt, math, sys, os

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SERIF = "'Cormorant Garamond', 'Cinzel', Georgia, 'Times New Roman', serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, monospace"
BG0, BG1 = "#0a0000", "#140103"
BLOOD, BRIGHT, DEEP, DIM, TXT, MUTED = "#c1121f", "#ff2a2a", "#5c0008", "#3a0005", "#f2e6e6", "#9c6b6b"
UPDATED = "ATUALIZADO 10 DEZ 2026"

# ---------- dados ----------
raw = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "days.txt")).read().strip()
DAYS = dict((k, int(v)) for k, v in (x.split(":") for x in raw.split(",")))
START = dt.date(2025, 12, 7)
SERIES = [(START + dt.timedelta(i), DAYS.get((START + dt.timedelta(i)).isoformat(), 0)) for i in range(369)]
TOTAL = 1883
BEST_STREAK = 8
ACTIVE_DAYS = len(DAYS)

TOP_REPOS = [  # commits totais no repositório (todo o histórico)
    ("rnccmi", "RNC · não conformidades", 971),
    ("studio", "Studio", 200),
    ("mapa-dieta-cmi", "Mapa de dietas · SND", 154),
    ("hds-vision", "HDS Vision · câmeras", 132),
    ("oracle-report-system", "Oracle Report System", 101),
    ("materno-infantil-betim", "Materno Infantil Betim", 21),
]
LANGS = [("TypeScript", 71.8), ("Go", 8.5), ("JavaScript", 6.8), ("PL/pgSQL", 5.1), ("HTML", 5.0), ("Python", 1.7), ("Outros", 1.1)]
LANG_COL = ["#ff2a2a", "#c1121f", "#8b0000", "#e85d5d", "#5c0008", "#b33a3a", "#3a0005"]


def crt_parts(w, h, seed=0):
    """Overlay CRT: linhas de varredura, faixa rolando, cintilação e fatia com glitch."""
    d1, d2 = 2.3 + seed * 0.7, 5 + seed * 1.3
    defs = f'''
 <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".45"/></pattern>
 <linearGradient id="rollg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff2a2a" stop-opacity="0"/><stop offset=".5" stop-color="#ff6b6b" stop-opacity=".10"/><stop offset="1" stop-color="#ff2a2a" stop-opacity="0"/></linearGradient>
 <radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
 <clipPath id="sl"><rect x="0" y="0" width="{w}" height="10">
   <animate attributeName="y" dur="{d2}s" repeatCount="indefinite" calcMode="discrete" values="-20;{h*.18:.0f};-20;{h*.55:.0f};-20;-20;{h*.8:.0f};-20;-20;-20"/>
   <animate attributeName="height" dur="{d1}s" repeatCount="indefinite" calcMode="discrete" values="6;14;4;22;8"/>
 </rect></clipPath>
 <style>
  .flick{{animation:fl 4s steps(1) infinite}}
  @keyframes fl{{0%,100%{{opacity:1}}7%{{opacity:.86}}8%{{opacity:1}}41%{{opacity:.93}}42%{{opacity:1}}77%{{opacity:.82}}78%{{opacity:1}}}}
  .roll{{animation:rl 7s linear infinite}}
  @keyframes rl{{from{{transform:translateY(-80px)}}to{{transform:translateY({h+80}px)}}}}
  .gl{{animation:gx {d1:.1f}s steps(1) infinite}}
  @keyframes gx{{0%{{transform:translate(-9px,0)}}25%{{transform:translate(7px,0)}}50%{{transform:translate(-4px,0)}}75%{{transform:translate(12px,0)}}}}
 </style>'''
    over = f'''
<use href="#crtc" class="gl" clip-path="url(#sl)" opacity=".9"/>
<use href="#crtc" clip-path="url(#sl)" transform="translate(3 0)" style="mix-blend-mode:screen" opacity=".35" fill="#00e5ff"/>
<rect width="{w}" height="{h}" fill="url(#scan)" pointer-events="none"/>
<rect class="roll" x="0" y="0" width="{w}" height="80" fill="url(#rollg)" pointer-events="none"/>
<rect width="{w}" height="{h}" fill="url(#vig)" pointer-events="none"/>'''
    return defs, over


def svg(w, h, body, extra_defs="", crt=False, seed=0):
    if crt:
        d, o = crt_parts(w, h, seed)
        extra_defs += d
        body = f'<g id="crtc" class="flick">{body}</g>{o}'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG0}"/><stop offset="1" stop-color="{BG1}"/></linearGradient>
 <linearGradient id="hbar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{DEEP}"/><stop offset="1" stop-color="{BRIGHT}"/></linearGradient>
 <linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BRIGHT}" stop-opacity=".55"/><stop offset="1" stop-color="{BRIGHT}" stop-opacity="0"/></linearGradient>
 <filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <style>
  .grow{{animation:g 1.4s cubic-bezier(.2,.8,.2,1) both;transform-box:fill-box;transform-origin:left}}
  @keyframes g{{from{{transform:scaleX(0)}}}}
  .draw{{stroke-dasharray:1;stroke-dashoffset:1;animation:d 3s ease-out forwards}}
  @keyframes d{{to{{stroke-dashoffset:0}}}}
  .fade{{animation:f 1.6s ease-out both}} @keyframes f{{from{{opacity:0}}}}
  .pulse{{animation:p 3.5s ease-in-out infinite}} @keyframes p{{50%{{opacity:.45}}}}
  .drip{{animation:dr 4s ease-in infinite;transform-box:fill-box;transform-origin:top}}
  @keyframes dr{{0%,60%{{transform:scaleY(.4)}}85%{{transform:scaleY(1)}}100%{{transform:scaleY(1);opacity:0}}}}
 </style>
 {extra_defs}
</defs>
{body}
</svg>'''


def panel(w, h, kicker=None, right=None, right2=None):
    """Painel escuro com base vermelha (como no modelo) e cantos ornamentados."""
    b = f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#bg)"/>'
    b += f'<rect x="0" y="{h-3}" width="{w}" height="3" fill="{BLOOD}"/>'
    for x, y, sx, sy in [(8, 8, 1, 1), (w-8, 8, -1, 1)]:
        b += f'<path d="M{x} {y+16} L{x} {y} L{x+sx*16} {y}" stroke="{DIM}" stroke-width="1.5" fill="none"/>'
    if kicker:
        b += f'<text x="28" y="30" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{BLOOD}">{kicker}</text>'
    if right:
        b += f'<text x="{w-28}" y="30" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{MUTED}">{right}</text>'
    if right2:
        b += f'<text x="{w-28}" y="45" text-anchor="end" font-family="{MONO}" font-size="9" letter-spacing="2" fill="{DIM}">{right2}</text>'
    return b


def fangs(x, y, s=1, col=BRIGHT):
    return (f'<path d="M{x-6*s} {y} L{x-3*s} {y+7*s} L{x-0.5*s} {y} Z M{x+0.5*s} {y} L{x+3*s} {y+7*s} L{x+6*s} {y} Z" fill="{col}"/>')


def write(name, content):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(content)


# ---------- títulos de seção ----------
def heading(slug, kicker, title):
    w, h = 1000, 110
    tw = len(title) * 16 + 50
    cx = w / 2
    b = f'<text x="{cx}" y="30" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="6" fill="{BLOOD}">{kicker}</text>'
    b += f'<text class="fade" x="{cx}" y="76" text-anchor="middle" font-family="{SERIF}" font-size="40" fill="{TXT}">{title}</text>'
    b += f'<line x1="0" y1="64" x2="{cx-tw/2-26}" y2="64" stroke="{DIM}"/>'
    b += f'<line x1="{cx+tw/2+26}" y1="64" x2="{w}" y2="64" stroke="{DIM}"/>'
    for sx in (-1, 1):
        px = cx + sx * (tw / 2 + 12)
        b += f'<path class="pulse" d="M{px} 58 L{px+5} 64 L{px} 70 L{px-5} 64 Z" fill="{BLOOD}"/>'
    b += fangs(cx, 86, 1.2, DEEP)
    write(f"titulo-{slug}.svg", svg(w, h, b))


heading("sobre", "", "Sobre mim")
heading("arsenal", "", "Tecnologias")
heading("atividade", "", "Contribuições")
heading("registro", "", "Números")
heading("criptas", "", "Repositórios e linguagens")


# ---------- divisor ----------
def divider():
    w, h = 1000, 40
    path = "M20 22 " + " ".join(f"Q{20+i*40+20} {22+(4 if i%2 else -4)} {20+(i+1)*40} 22" for i in range(24))
    b = f'<path d="{path}" stroke="{DEEP}" stroke-width="1.5" fill="none"/>'
    for x in (80, 920):
        b += f'<path d="M{x-5} 17 L{x+5} 27 M{x+5} 17 L{x-5} 27" stroke="{BLOOD}" stroke-width="1.5"/>'
    # morceguinho no centro
    b += (f'<path d="M500 14 q-6 -2 -10 4 q-8 -6 -16 2 q8 0 12 6 q4 -3 8 -1 q2 4 6 4 q4 0 6 -4 q4 -2 8 1 q4 -6 12 -6 q-8 -8 -16 -2 q-4 -6 -10 -4 z" fill="{BLOOD}"/>')
    # gotas
    for x, dl in ((300, 0), (640, 1.7)):
        b += f'<path class="drip" style="animation-delay:{dl}s" d="M{x} 23 q2 6 0 9 q-2 -3 0 -9z" fill="{BLOOD}"/>'
    write("divisor.svg", svg(w, h, b))


divider()


# ---------- emblema: banco de dados vampiro (original) ----------
def eye_crt():
    """Monitor CRT com um olho vermelho que pisca, pupila pulsando e glitch."""
    w, h = 340, 400
    import random
    rnd = random.Random(7)
    b = f'<rect width="{w}" height="{h}" fill="#050000"/>'
    b += f'<rect x="14" y="14" width="{w-28}" height="{h-28}" rx="26" fill="#0d0001" stroke="#2a0004" stroke-width="3"/>'
    # cabeçalho tipo terminal
    b += f'<text x="34" y="46" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{BLOOD}">ORACLE · SOULMV</text>'
    b += f'<text x="{w-34}" y="46" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{BRIGHT}"><tspan class="pulse">● ONLINE</tspan></text>'
    b += f'<line x1="34" y1="56" x2="{w-34}" y2="56" stroke="{DIM}"/>'
    # olho
    cx, cy = w / 2, 160
    b += f'<g class="blink">'
    b += f'<path d="M50 {cy} Q{cx} {cy-105} {w-50} {cy} Q{cx} {cy+105} 50 {cy} Z" fill="#1a0003" stroke="{BLOOD}" stroke-width="2.5"/>'
    b += f'<clipPath id="eyeclip"><path d="M50 {cy} Q{cx} {cy-105} {w-50} {cy} Q{cx} {cy+105} 50 {cy} Z"/></clipPath>'
    b += f'<g clip-path="url(#eyeclip)"><g class="look">'
    b += f'<circle cx="{cx}" cy="{cy}" r="56" fill="#5c0008"/>'
    for i in range(72):
        a = i * 5 * math.pi / 180
        r1, r2 = 22 + rnd.random() * 6, 50 + rnd.random() * 6
        col = BRIGHT if i % 3 else "#ff8a8a"
        b += f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+r2*math.cos(a):.1f}" y2="{cy+r2*math.sin(a):.1f}" stroke="{col}" stroke-width="1" opacity=".7"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="56" fill="none" stroke="#0a0000" stroke-width="5"/>'
    b += f'<circle class="pupil" cx="{cx}" cy="{cy}" r="22" fill="#000"/>'
    b += f'<circle cx="{cx+12}" cy="{cy-14}" r="6" fill="#fff" opacity=".85"/>'
    b += '</g></g></g>'
    # linhas de dados
    y = 278
    for row in range(5):
        txt = "".join(rnd.choice("01ABCDEF·:/#") for _ in range(30))
        b += f'<text x="34" y="{y+row*16}" font-family="{MONO}" font-size="10" letter-spacing="1" fill="{BLOOD if row % 2 else DEEP}"><tspan class="type" style="animation-delay:{row*.4}s">{txt}</tspan></text>'
    defs = """<style>
  .blink{transform-box:fill-box;transform-origin:center;animation:bk 6s infinite}
  @keyframes bk{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.06)}}
  .look{animation:lk 9s ease-in-out infinite}
  @keyframes lk{0%,100%{transform:translate(0,0)}30%{transform:translate(-22px,2px)}60%{transform:translate(18px,-3px)}}
  .pupil{transform-box:fill-box;transform-origin:center;animation:pp 3s ease-in-out infinite}
  @keyframes pp{50%{transform:scale(1.35)}}
  .type{animation:ty 2.4s steps(1) infinite}
  @keyframes ty{0%{opacity:1}50%{opacity:.35}}
 </style>"""
    write("olho.svg", svg(w, h, b, extra_defs=defs, crt=True, seed=5))


eye_crt()


def banner():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "banner-base.svg"), encoding="utf-8").read()
    head, rest = src.split("<defs>", 1)
    defs, rest = rest.split("</defs>", 1)
    body = rest.rsplit("</svg>", 1)[0]
    d, o = crt_parts(1200, 340, 6)
    out = f'{head}<defs>{defs}{d}</defs><g id="crtc" class="flick">{body}</g>{o}</svg>'
    write("banner.svg", out)


banner()


# ---------- painel de citação ----------
def quote():
    w, h = 1000, 170
    b = f'<rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="4" height="{h}" fill="{BLOOD}"/>'
    b += f'<text x="40" y="62" font-family="{SERIF}" font-style="italic" font-size="30" fill="{TXT}">“A noite é longa, mas o banco de dados nunca dorme.”</text>'
    b += f'<text x="40" y="94" font-family="{MONO}" font-size="10" letter-spacing="4" fill="{BLOOD}">GABRIEL REIS  ·  DO PLANTÃO NOTURNO</text>'
    b += f'<line x1="40" y1="116" x2="760" y2="116" stroke="{DIM}"/>'
    b += f'<text x="40" y="142" font-family="{MONO}" font-size="12" fill="{MUTED}">Mesma regra vale pro código: leia o plano de execução antes de culpar o índice.</text>'
    # selo: lua de sangue com morcego
    cx, cy = 890, 85
    b += f'<circle cx="{cx}" cy="{cy}" r="62" fill="none" stroke="{DEEP}" stroke-width="2"/>'
    b += f'<circle class="pulse" cx="{cx}" cy="{cy}" r="48" fill="{DEEP}" opacity=".6"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="40" fill="#7a0010"/>'
    b += (f'<path transform="translate({cx} {cy-4}) scale(1.6)" d="M0 -4 q-6 -2 -10 4 q-8 -6 -16 2 q8 0 12 6 q4 -3 8 -1 q2 4 6 4 q4 0 6 -4 q4 -2 8 1 q4 -6 12 -6 q-8 -8 -16 -2 q-4 -6 -10 -4 z" fill="{BG0}"/>')
    write("citacao.svg", svg(w, h, b))




# ---------- gráfico de contribuições (linha diária) ----------
def contributions():
    w, h = 1000, 260
    x0, x1, y0, y1 = 40, 970, 70, 220
    mx = max(c for _, c in SERIES)
    n = len(SERIES)
    pts = [(x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * math.sqrt(c / mx)) for i, (_, c) in enumerate(SERIES)]
    line = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    b = panel(w, h, "ATIVIDADE DE CONTRIBUIÇÃO", f"{TOTAL:,} NO ÚLTIMO ANO".replace(",", "."), UPDATED)
    for k in range(4):
        yy = y0 + (y1 - y0) * k / 3
        b += f'<line x1="{x0}" x2="{x1}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="#1f0204"/>'
    b += f'<path class="fade" d="{line} L{x1} {y1} L{x0} {y1} Z" fill="url(#area)"/>'
    b += f'<path class="draw" pathLength="1" d="{line}" fill="none" stroke="{BRIGHT}" stroke-width="1.4" filter="url(#gl)"/>'
    # meses
    meses = "JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ".split()
    for i, (d, _) in enumerate(SERIES):
        if d.day == 1:
            x = x0 + (x1 - x0) * i / (n - 1)
            b += f'<text x="{x:.1f}" y="{y1+22}" text-anchor="middle" font-family="{MONO}" font-size="9" letter-spacing="2" fill="{MUTED}">{meses[d.month-1]}</text>'
    # pico
    i_pk = max(range(n), key=lambda i: SERIES[i][1] if SERIES[i][0].year == 2026 else -1)
    px, py = pts[i_pk]
    b += f'<circle class="pulse" cx="{px:.1f}" cy="{py:.1f}" r="5" fill="none" stroke="{BRIGHT}"/>'
    b += f'<text x="{px+10:.1f}" y="{py+4:.1f}" font-family="{MONO}" font-size="10" fill="{TXT}">pico · {SERIES[i_pk][1]} em 10 jul</text>'
    write("contribuicoes.svg", svg(w, h, b, crt=True, seed=0))


contributions()


# ---------- painel de números ----------
def numbers():
    w, h = 1000, 150
    items = [("CONTRIBUIÇÕES", f"{TOTAL:,}".replace(",", ".")), ("MAIOR SEQUÊNCIA", f"{BEST_STREAK} dias"),
             ("DIAS ATIVOS", str(ACTIVE_DAYS)), ("COMMITS · TOP 6", "1.579"), ("REPOS NOVOS · 2026", "16")]
    b = panel(w, h)
    cw = (w - 40) / len(items)
    for i, (k, v) in enumerate(items):
        cx = 20 + cw * i + cw / 2
        if i:
            b += f'<line x1="{20+cw*i:.1f}" x2="{20+cw*i:.1f}" y1="30" y2="120" stroke="{DIM}"/>'
        b += f'<text x="{cx:.1f}" y="44" text-anchor="middle" font-family="{MONO}" font-size="9" letter-spacing="3" fill="{BLOOD}">{k}</text>'
        b += f'<text class="fade" style="animation-delay:{i*.15}s" x="{cx:.1f}" y="96" text-anchor="middle" font-family="{SERIF}" font-size="44" fill="{TXT}">{v}</text>'
    b += f'<text x="28" y="{h-14}" font-family="{MONO}" font-size="8" letter-spacing="2" fill="{DIM}">{UPDATED}</text>'
    write("numeros.svg", svg(w, h, b, crt=True, seed=1))


numbers()


# ---------- repositórios mais alimentados ----------
def top_repos():
    w, h = 490, 330
    b = panel(w, h, "REPOSITÓRIOS COM MAIS COMMITS", "COMMITS")
    mx = TOP_REPOS[0][2]
    for i, (_, label, n) in enumerate(TOP_REPOS):
        y = 62 + i * 42
        L = max(6, 300 * n / mx)
        b += f'<text x="28" y="{y+13}" font-family="{SERIF}" font-size="20" fill="{BLOOD}">{["I","II","III","IV","V","VI"][i]}</text>'
        b += f'<text x="68" y="{y+6}" font-family="{SERIF}" font-size="15" fill="{TXT}">{label}</text>'
        b += f'<rect x="68" y="{y+14}" width="300" height="6" fill="#1a0003"/>'
        b += f'<rect class="grow" style="animation-delay:{i*.12}s" x="68" y="{y+14}" width="{L:.1f}" height="6" fill="url(#hbar)"/>'
        b += f'<text x="{w-28}" y="{y+18}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{BRIGHT}">{n:,}</text>'.replace(",", ".")
    write("repos-top.svg", svg(w, h, b, crt=True, seed=2))


top_repos()


# ---------- linguagens (donut) ----------
def languages():
    w, h = 490, 330
    b = panel(w, h, "LINGUAGENS MAIS USADAS", "POR COMMITS")
    cx, cy, r = 130, 185, 82
    circ = 2 * math.pi * r
    off = 0
    for (name, p), col in zip(LANGS, LANG_COL):
        seg = circ * p / 100
        b += (f'<circle class="fade" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="26" '
              f'stroke-dasharray="{seg:.2f} {circ-seg:.2f}" stroke-dashoffset="{-off:.2f}" transform="rotate(-90 {cx} {cy})"/>')
        off += seg
    b += f'<circle cx="{cx}" cy="{cy}" r="62" fill="{BG0}"/>'
    b += f'<text x="{cx}" y="{cy-2}" text-anchor="middle" font-family="{SERIF}" font-size="30" fill="{TXT}">TS</text>'
    b += f'<text x="{cx}" y="{cy+18}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{MUTED}">71,8%</text>'
    for i, ((name, p), col) in enumerate(zip(LANGS, LANG_COL)):
        y = 92 + i * 30
        b += f'<path d="M265 {y-9} L272 {y-2} L265 {y+5} L258 {y-2} Z" fill="{col}"/>'
        b += f'<text x="284" y="{y+3}" font-family="{SERIF}" font-size="16" fill="{TXT}">{name}</text>'
        b += f'<text x="{w-28}" y="{y+3}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">{str(p).replace(".", ",")}%</text>'
    write("linguagens.svg", svg(w, h, b, crt=True, seed=3))


languages()


# ---------- ciclo lunar (contribuições por mês) ----------
def moons():
    w, h = 1000, 200
    by = {}
    for d, c in SERIES:
        if d >= dt.date(2026, 1, 1) or d.month == 12:
            key = (d.year, d.month)
            by[key] = by.get(key, 0) + c
    keys = sorted(by)[-12:]
    mx = max(by[k] for k in keys)
    meses = "JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ".split()
    b = panel(w, h, "CONTRIBUIÇÕES POR MÊS")
    step = (w - 80) / len(keys)
    for i, k in enumerate(keys):
        v = by[k]
        cx = 40 + step * i + step / 2
        frac = v / mx
        b += f'<circle cx="{cx:.1f}" cy="100" r="26" fill="#140103" stroke="{DIM}"/>'
        if v:
            rr = 26 * (0.35 + 0.65 * math.sqrt(frac))
            op = 0.35 + 0.65 * frac
            b += f'<circle class="pulse" style="animation-delay:{i*.3}s" cx="{cx:.1f}" cy="100" r="{rr+6:.1f}" fill="{BRIGHT}" opacity="{op*0.25:.2f}"/>'
            b += f'<circle cx="{cx:.1f}" cy="100" r="{rr:.1f}" fill="{BLOOD}" opacity="{op:.2f}"/>'
        b += f'<text x="{cx:.1f}" y="152" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{TXT if v else DIM}">{v}</text>'
        b += f'<text x="{cx:.1f}" y="172" text-anchor="middle" font-family="{MONO}" font-size="9" letter-spacing="2" fill="{MUTED}">{meses[k[1]-1]}</text>'
    write("ciclo-lunar.svg", svg(w, h, b, crt=True, seed=4))


moons()


# ---------- botões de contato ----------
def button(slug, label):
    w, h = 200, 50
    b = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" fill="{BG0}" stroke="{BLOOD}" stroke-width="1.5"/>'
    b += fangs(w / 2, 1, 1, BLOOD)
    b += f'<text x="{w/2}" y="31" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="5" fill="{TXT}">{label}</text>'
    write(f"btn-{slug}.svg", svg(w, h, b))




# ---------- rodapé ----------
def footer():
    w, h = 1000, 120
    b = ""
    for i, x in enumerate((420, 500, 580)):
        s = 1.4 if i == 1 else 1
        b += (f'<path class="pulse" style="animation-delay:{i*.5}s" transform="translate({x} 40) scale({s})" d="M0 -4 q-6 -2 -10 4 q-8 -6 -16 2 q8 0 12 6 q4 -3 8 -1 q2 4 6 4 q4 0 6 -4 q4 -2 8 1 q4 -6 12 -6 q-8 -8 -16 -2 q-4 -6 -10 -4 z" fill="{BLOOD}"/>')
    b += f'<text x="500" y="90" text-anchor="middle" font-family="{SERIF}" font-size="16" fill="{MUTED}">© Gabriel Reis · Minas Gerais, Brasil</text>'
    write("rodape.svg", svg(w, h, b))


footer()
print("ok")
