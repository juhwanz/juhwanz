"""Generate custom SVG assets for the juhwanz GitHub profile README."""
import os
import random
import sys

OUT = sys.argv[1]
PT = os.environ.get("PREVIEW_T")
PREVIEW = ("*{animation-delay:-%ss !important;animation-play-state:paused !important}" % PT) if PT else ""
os.makedirs(OUT, exist_ok=True)

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR','Malgun Gothic',sans-serif"
MONO = "'SFMono-Regular',Menlo,Consolas,'D2Coding','Noto Sans Mono CJK KR',monospace"

BG = "#0d1117"
PANEL = "#161b22"
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
GREEN = "#3fb950"
AMBER = "#d29922"
RED = "#f85149"
TEAL = "#2C9CB5"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text_w(s, fs, mono=False):
    w = 0.0
    for ch in s:
        if ord(ch) > 0x2E80:
            w += fs * (1.0 if not mono else 1.15)
        elif ch == " ":
            w += fs * (0.6 if mono else 0.3)
        else:
            w += fs * (0.6 if mono else 0.56)
    return w


def frame(w, h, body, style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<defs>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#2C5364"/><stop offset="0.5" stop-color="{TEAL}"/><stop offset="1" stop-color="#203A43"/>
  </linearGradient>
</defs>
<style>
  .sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
  {style}
  {PREVIEW}
</style>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{BG}" stroke="url(#edge)" stroke-width="1.5"/>
{body}
</svg>
'''


def window_bar(w, title, right=""):
    return f'''<path d="M1 17 a16 16 0 0 1 16 -16 h{w-34} a16 16 0 0 1 16 16 v27 h-{w-2} z" fill="{PANEL}"/>
<line x1="1" y1="44" x2="{w-1}" y2="44" stroke="{BORDER}"/>
<circle cx="24" cy="22" r="6" fill="#ff5f56"/><circle cx="44" cy="22" r="6" fill="#ffbd2e"/><circle cx="64" cy="22" r="6" fill="#27c93f"/>
<text x="88" y="27" class="mono" font-size="13" fill="{MUTED}">{esc(title)}</text>
{right}'''


# ---------------------------------------------------------------- hero
def hero():
    W, H = 840, 380
    random.seed(7)
    pill_w = 232
    pill = f'''<g transform="translate({W-pill_w-18},11)">
  <rect width="{pill_w}" height="22" rx="11" fill="#0f2a1a" stroke="#238636"/>
  <circle cx="16" cy="11" r="4" fill="{GREEN}"><animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/></circle>
  <circle cx="16" cy="11" r="4" fill="none" stroke="{GREEN}"><animate attributeName="r" values="4;10" dur="1.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0" dur="1.6s" repeatCount="indefinite"/></circle>
  <text x="30" y="15.5" class="sans" font-size="12" font-weight="600" fill="{GREEN}">All Systems Operational</text>
</g>'''
    body = [window_bar(W, "juhwanz / status", pill)]
    body.append(f'<text x="40" y="104" class="sans" font-size="44" font-weight="800" fill="{TEXT}" letter-spacing="-1">Hong Ju Hwan</text>')
    body.append(f'<text x="42" y="134" class="sans" font-size="17" fill="{MUTED}">Backend Developer <tspan fill="{TEAL}">·</tspan> Java / Spring <tspan fill="{TEAL}">·</tspan> 신한DS 금융 SW 아카데미 7기</text>')

    rows = ["Transaction Integrity", "Concurrency Control", "Idempotency", "Failure Recovery"]
    cells, cw, gap = 42, 8, 3.4
    x0, y0, rh = 230, 168, 27
    body.append(f'<text x="40" y="{y0-8}" class="mono" font-size="11" fill="{MUTED}" letter-spacing="1.5">COMPONENTS</text>')
    body.append(f'<text x="{x0}" y="{y0-8}" class="mono" font-size="11" fill="{MUTED}">incidents appear… and heal before users notice</text>')
    style = []
    k = 0
    for r, name in enumerate(rows):
        y = y0 + r * rh
        body.append(f'<text x="40" y="{y+14}" class="mono" font-size="13" fill="#c9d1d9">{name}</text>')
        bad = set(random.sample(range(cells), 3))
        for c in range(cells):
            x = x0 + c * (cw + gap)
            if c in bad:
                delay = round(random.uniform(0, 5), 2)
                body.append(f'<rect x="{x:.1f}" y="{y}" width="{cw}" height="18" rx="2" fill="{GREEN}" style="animation:heal 6s {delay}s infinite"/>')
                k += 1
            else:
                body.append(f'<rect x="{x:.1f}" y="{y}" width="{cw}" height="18" rx="2" fill="{GREEN}" opacity="0.85"/>')
        body.append(f'<text x="{W-40}" y="{y+14}" class="sans" font-size="12" font-weight="600" fill="{GREEN}" text-anchor="end">Operational</text>')
    style.append(f"@keyframes heal{{0%,8%{{fill:{RED}}}25%{{fill:{AMBER}}}45%,100%{{fill:{GREEN}}}}}")

    my = y0 + 4 * rh + 26
    body.append(f'<line x1="40" y1="{my}" x2="{W-40}" y2="{my}" stroke="{BORDER}" stroke-dasharray="3 4"/>')
    body.append(f'<text x="{W/2}" y="{my+40}" class="sans" font-size="21" font-weight="700" fill="{TEXT}" text-anchor="middle"><tspan fill="{TEAL}">“</tspan> 사용자에게는 새로운 경험만, 장애는 보이지 않는 곳에서 <tspan fill="{TEAL}">”</tspan></text>')
    body.append(f'<text x="{W/2}" y="{my+66}" class="sans" font-size="13" fill="{MUTED}" text-anchor="middle">장애는 뒤에서 조용히 감지하고, 복구하고, 다시 일어나지 않게 만듭니다.</text>')
    return frame(W, H, "\n".join(body), "\n".join(style))


# ---------------------------------------------------------------- behind the scenes
def behind():
    W, H = 840, 330
    body = [window_bar(W, "behind-the-scenes.log  —  tail -f")]
    # user panel
    ux, uy, uw, uh = 24, 64, 230, 246
    body.append(f'<rect x="{ux}" y="{uy}" width="{uw}" height="{uh}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>')
    body.append(f'<text x="{ux+uw/2}" y="{uy+26}" class="mono" font-size="11" fill="{MUTED}" text-anchor="middle" letter-spacing="1.5">WHAT USER SEES</text>')
    body.append(f'<rect x="{ux+30}" y="{uy+56}" width="{uw-60}" height="40" rx="10" fill="{TEAL}"/>')
    body.append(f'<text x="{ux+uw/2}" y="{uy+81}" class="sans" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">주문하기</text>')
    body.append(f'<g class="ok"><circle cx="{ux+uw/2}" cy="{uy+148}" r="22" fill="#0f2a1a" stroke="{GREEN}" stroke-width="2"/>'
                f'<path d="M{ux+uw/2-10} {uy+148} l7 7 l13 -14" stroke="{GREEN}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<text x="{ux+uw/2}" y="{uy+196}" class="sans" font-size="15" font-weight="700" fill="{TEXT}" text-anchor="middle">주문이 완료되었어요</text>'
                f'<text x="{ux+uw/2}" y="{uy+220}" class="sans" font-size="12" fill="{MUTED}" text-anchor="middle">(아무 일도 없었다)</text></g>')

    lines = [
        ("REQ ", TEAL, "POST /orders  product=42  qty=1"),
        ("WARN", AMBER, "lock busy on product:42 → enter Redis ZSet queue"),
        ("INFO", MUTED, "lock acquired (outside tx) · stock 3 → 2"),
        ("WARN", AMBER, "duplicate request · same Idempotency-Key"),
        ("INFO", MUTED, "→ return previous result, no double order"),
        ("ERR ", RED, "payment callback failed · status=PENDING"),
        ("INFO", MUTED, "state transition guard → recovery job scheduled"),
        ("INFO", MUTED, "AFTER_COMMIT → product cache evicted"),
        ("OK  ", GREEN, "recovered · user impact: none"),
    ]
    T = 14.0
    style = []
    lx, ly, lh = 282, 84, 26
    for i, (lvl, col, msg) in enumerate(lines):
        start = 0.6 + i * 1.05
        a = start / T * 100
        b = (start + 0.25) / T * 100
        style.append(f"@keyframes l{i}{{0%,{a:.1f}%{{opacity:0;transform:translateX(-6px)}}{b:.1f}%,90%{{opacity:1;transform:none}}96%,100%{{opacity:0}}}}")
        style.append(f".l{i}{{animation:l{i} {T}s infinite}}")
        y = ly + i * lh
        body.append(f'<g class="l{i}"><text x="{lx}" y="{y}" class="mono" font-size="13"><tspan fill="#484f58">{i+1:02d}  </tspan>'
                    f'<tspan fill="{col}" font-weight="700">{lvl}</tspan><tspan fill="#c9d1d9">  {esc(msg)}</tspan></text></g>')
    ok_start = (0.6 + len(lines) * 1.05 - 0.6) / T * 100
    style.append(f"@keyframes ok{{0%,{ok_start:.1f}%{{opacity:0}}{ok_start+3:.1f}%,90%{{opacity:1}}96%,100%{{opacity:0}}}}")
    style.append(f".ok{{animation:ok {T}s infinite}}")
    # cursor
    body.append(f'<rect x="{lx}" y="{ly + len(lines)*lh - 13}" width="8" height="15" fill="{TEAL}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    return frame(W, H, "\n".join(body), "\n".join(style))


# ---------------------------------------------------------------- project cards
def chip(x, y, label, color, fs=12, mono=True, h=24):
    w = text_w(label, fs, mono) + 20
    return w, (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-opacity="0.55"/>'
               f'<text x="{x + w/2:.1f}" y="{y + h/2 + fs*0.36:.1f}" class="{"mono" if mono else "sans"}" font-size="{fs}" fill="{color}" text-anchor="middle">{esc(label)}</text>')


def card(fname, accent, kind, title, tagline, flow, role, tags):
    W, H = 840, 216
    body = [f'<rect x="1" y="20" width="5" height="{H-40}" rx="2.5" fill="{accent}"/>']
    body.append(f'<text x="34" y="40" class="mono" font-size="11" fill="{accent}" letter-spacing="1.5">{esc(kind)}</text>')
    body.append(f'<text x="32" y="80" class="sans" font-size="32" font-weight="800" fill="{TEXT}" letter-spacing="-0.5">{esc(title)}</text>')
    body.append(f'<text x="34" y="108" class="sans" font-size="15" fill="#c9d1d9">{esc(tagline)}</text>')
    if role:
        rw = text_w(role, 12, False) + 70
        body.append(f'<rect x="{W-24-rw:.1f}" y="22" width="{rw:.1f}" height="28" rx="8" fill="{PANEL}" stroke="{BORDER}"/>'
                    f'<text x="{W-24-rw+12:.1f}" y="40" class="mono" font-size="10" fill="{MUTED}" letter-spacing="1">ROLE</text>'
                    f'<text x="{W-24-rw+50:.1f}" y="40.5" class="sans" font-size="12" font-weight="600" fill="{TEXT}">{esc(role)}</text>')
    # flow
    x, y = 34, 130
    style = []
    n = len(flow)
    for i, step in enumerate(flow):
        w, svg = chip(x, y, step, accent, 12, False, 26)
        d = i * 0.35
        style.append(f".f{i}{{animation:pulse 4.5s {d:.2f}s infinite}}")
        body.append(f'<g class="f{i}">{svg}</g>')
        x += w
        if i < n - 1:
            body.append(f'<path d="M{x+6:.1f} {y+13} h12 m-5 -4 l5 4 l-5 4" stroke="{MUTED}" fill="none" stroke-width="1.4"/>')
            x += 24
    style.append("@keyframes pulse{0%,100%{opacity:.55}12%{opacity:1}30%{opacity:.55}}")
    # tags
    x, y = 34, 174
    for t in tags:
        w, svg = chip(x, y, t, MUTED, 11, True, 22)
        body.append(svg)
        x += w + 8
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(frame(W, H, "\n".join(body), "\n".join(style)))


def footer():
    W, H = 840, 92
    body = [f'<circle cx="40" cy="46" r="5" fill="{GREEN}"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/></circle>',
            f'<text x="56" y="51" class="mono" font-size="13" fill="{TEXT}">All systems operational</text>',
            f'<text x="56" y="70" class="mono" font-size="11" fill="{MUTED}">last incident: handled quietly, behind the scenes</text>',
            f'<text x="{W-40}" y="51" class="sans" font-size="14" font-weight="600" fill="{TEXT}" text-anchor="end">방문해 주셔서 감사합니다</text>',
            f'<text x="{W-40}" y="70" class="sans" font-size="12" fill="{MUTED}" text-anchor="end">오늘도 장애 없는 하루 되세요 :)</text>']
    return frame(W, H, "\n".join(body))


with open(os.path.join(OUT, "hero.svg"), "w") as f:
    f.write(hero())
with open(os.path.join(OUT, "behind-the-scenes.svg"), "w") as f:
    f.write(behind())
with open(os.path.join(OUT, "footer.svg"), "w") as f:
    f.write(footer())

card("card-donworry.svg", TEAL, "TEAM PROJECT  ·  신한DS 금융 SW 아카데미 7기", "DonWorry",
     "가맹점 결제·정산 관리 + 이상거래(FDS)·내부자 이상 접근 대응 B2B 서비스",
     ["결제", "위험평가", "의심 결제 보류", "AI 조사", "직원 판정", "정산 D+3"],
     "identity 모듈 · Frontend",
     ["Java 21", "Spring Modulith", "Spring Security", "MariaDB", "React", "FastAPI", "89 ADRs"])
card("card-eshop.svg", "#EF652A", "PERSONAL PROJECT  ·  BACKEND PoC", "E-Shop",
     "고트래픽 주문 환경의 재고 정합성·멱등성·상품 단위 대기열 검증",
     ["주문 요청", "ZSet 대기열", "분산 락", "재고 차감", "멱등 주문", "캐시 무효화"],
     "Solo",
     ["Java 21", "Spring Boot 3.3", "Redisson", "QueryDSL", "Testcontainers", "k6"])
card("card-cakeshop.svg", "#E86A92", "TEAM PROJECT  ·  신한DS 금융 SW 아카데미 7기", "CakeShop",
     "상품 탐색부터 주문·결제·픽업, 커뮤니티·관리자 운영까지 연결한 커머스",
     ["탐색", "주문", "결제", "실패 복구", "픽업", "DonWorry 연동"],
     "",
     ["Java 21", "Spring Boot 4", "MyBatis", "Flyway", "AWS S3", "Testcontainers"])
print("ok")
