from font import draw_text, text_w
from canvas import Canvas

BG = (247, 244, 236)
INK = (17, 17, 17)
NAVY = (27, 42, 74)
RED = (192, 57, 43)
BLUE = (21, 101, 192)
SEA = (18, 69, 120)
WHITE = (255, 255, 255)
GUTTER = 10

def box(cv, x, y, w, h, border=3, color=NAVY):
    cv.rect(x, y, w, border, color)
    cv.rect(x, y + h - border, w, border, color)
    cv.rect(x, y, border, h, color)
    cv.rect(x + w - border, y, border, h, color)

def draw(cv):
    # Masthead
    cv.rect(0, 0, 1024, 86, NAVY)
    t1 = "THE WORLD IN ONE DAY"
    draw_text(cv.buf, cv.w, (1024 - text_w(t1, 6)) // 2, 25, t1, 6, WHITE, bold=True)
    
    cv.rect(0, 86, 1024, 42, WHITE)
    cv.rect(0, 126, 1024, 2, NAVY)
    t2 = "FRIDAY, 4 DECEMBER 2026"
    draw_text(cv.buf, cv.w, (1024 - text_w(t2, 4)) // 2, 94, t2, 4, NAVY, bold=True)

    # Hero panel
    hx, hy, hw, hh = 13, 138, 998, 210
    box(cv, hx, hy, hw, hh, 3, NAVY)
    draw_text(cv.buf, cv.w, hx + 16, hy + 14, "IRAN / GULF", 2, RED, bold=True)
    draw_text(cv.buf, cv.w, hx + 16, hy + 38, "IRAN: 3 TANKERS HIT MINES", 4, INK, bold=True)
    draw_text(cv.buf, cv.w, hx + 16, hy + 76, "US F-16 DOWN, PILOT SAFE", 4, INK, bold=True)
    draw_text(cv.buf, cv.w, hx + 16, hy + 124, "REVOLUTIONARY GUARD SAYS THREE TANKERS STRUCK MINES;", 2, INK)
    draw_text(cv.buf, cv.w, hx + 16, hy + 146, "PILOT RESCUED SAFE IN GULF WATERS.", 2, INK)

    # Hero illustration (right side)
    cv.rect(hx + 720, hy + 40, 260, 150, SEA)
    cv.rect(hx + 740, hy + 110, 130, 25, NAVY)
    cv.poly([(hx + 730, hy + 110), (hx + 740, hy + 110), (hx + 740, hy + 135)], NAVY)
    cv.rect(hx + 750, hy + 90, 25, 20, RED)
    cv.rect(hx + 780, hy + 90, 25, 20, WHITE)
    cv.rect(hx + 810, hy + 90, 25, 20, RED)
    cv.circle(hx + 910, hy + 120, 14, INK, fill=True)
    for dx, dy in [(-20,0),(20,0),(0,-20),(0,20),(-14,-14),(14,14),(-14,14),(14,-14)]:
        cv.line(hx + 910, hy + 120, hx + 910 + dx, hy + 120 + dy, INK)
    cv.burst(hx + 945, hy + 95, 18, RED)

    # Grid (3 cols x 2 rows)
    pw, ph = 326, 287
    cards = [
        ("USA / MARKETS", "-8%", ["NVIDIA DELAYS", "10-Q FILING"],
         ["Cites control weaknesses;", "about $330bn wiped."], "nvda"),
        ("USA", "-6,000", ["NOVEMBER", "PAYROLLS FALL"],
         ["vs +90,000 expected.", "Jobless rate 4.0%."], "jobs"),
        ("RUSSIA", "5 DEAD", ["BLAST AT NUCLEAR", "RESEARCH CENTRE"],
         ["Officials say no", "radiation leak."], "sarov"),
        ("INDONESIA", "62 DEAD", ["PAPUA RIOTS", "KILL 62"],
         ["Day's largest toll;", "thousands displaced."], "papua"),
        ("MARKETS", "< $50K", ["BITCOIN SLUMPS", "BELOW $50,000"],
         ["Down 13.6% on quantum-", "computing fears."], "btc"),
        ("CHINA", "STATE VISIT", ["KIM ENDS RARE", "CHINA VISIT"],
         ["Shown development as", "trip wraps up."], "kim"),
    ]

    for idx, (tag, stat, hl, sub, icon) in enumerate(cards):
        col = idx % 3
        row = idx // 3
        px = 13 + col * (pw + GUTTER)
        py = 358 + row * (ph + GUTTER)
        box(cv, px, py, pw, ph, 3, NAVY)
        draw_text(cv.buf, cv.w, px + 14, py + 14, tag.upper(), 2, RED, bold=True)
        if stat == "STATE VISIT":
            # Single line at scale 4 fits 264px within 298px inner width, giving clean 16px and 20px vertical margins
            draw_text(cv.buf, cv.w, px + 14, py + 44, "STATE VISIT", 4, RED, bold=True)
        else:
            draw_text(cv.buf, cv.w, px + 14, py + 38, stat.upper(), 5, RED, bold=True)
        for i, line in enumerate(hl):
            draw_text(cv.buf, cv.w, px + 14, py + 92 + i * 26, line.upper(), 3, INK, bold=True)
        for i, line in enumerate(sub):
            draw_text(cv.buf, cv.w, px + 14, py + 160 + i * 20, line.upper(), 2, INK)
        
        # Icons
        ix, iy = px + 240, py + 220
        if icon == "nvda":
            draw_text(cv.buf, cv.w, ix, iy - 16, "NVDA", 2, NAVY, bold=True)
            cv.line(ix, iy + 4, ix + 20, iy + 14, RED)
            cv.line(ix + 20, iy + 14, ix + 45, iy + 36, RED)
        elif icon == "jobs":
            cv.rect(ix, iy + 4, 12, 34, NAVY)
            cv.rect(ix + 16, iy + 16, 12, 22, NAVY)
            cv.rect(ix + 32, iy + 26, 12, 12, RED)
        elif icon == "sarov":
            cv.burst(ix + 25, iy + 20, 22, RED)
        elif icon == "papua":
            cv.poly([(ix + 25, iy), (ix + 5, iy + 38), (ix + 45, iy + 38)], RED)
            cv.poly([(ix + 25, iy + 14), (ix + 14, iy + 38), (ix + 36, iy + 38)], (240, 180, 40))
        elif icon == "btc":
            draw_text(cv.buf, cv.w, ix, iy - 16, "BTC", 2, NAVY, bold=True)
            cv.line(ix, iy + 6, ix + 22, iy + 18, RED)
            cv.line(ix + 22, iy + 18, ix + 46, iy + 38, RED)
        elif icon == "kim":
            cv.rect(ix, iy + 12, 14, 28, NAVY)
            cv.rect(ix + 17, iy, 16, 40, NAVY)
            cv.rect(ix + 36, iy + 16, 14, 24, NAVY)

    # Footer (4 micro-panels)
    footers = [
        ("UK & FRANCE:", "CALL TRANSCRIPT \"FAKE\""),
        ("CALIFORNIA STORM:", "3 DEAD IN FLOODS"),
        ("ETHIOPIA:", "BACKS PRES. SYSTEM"),
        ("PARIS:", "40 NATIONS VOW CLAMPDOWN"),
    ]
    def wrap_words(text, max_w, scale):
        lines, cur = [], ""
        for w in text.split(" "):
            cand = w if not cur else cur + " " + w
            if text_w(cand, scale) <= max_w:
                cur = cand
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    fw = 242
    for idx, (f1, f2) in enumerate(footers):
        fx = 13 + idx * (fw + GUTTER)
        fy = 952
        box(cv, fx, fy, fw, 62, 2, NAVY)
        draw_text(cv.buf, cv.w, fx + 10, fy + 6, f1.upper(), 2, RED, bold=True)
        for j, line in enumerate(wrap_words(f2.upper(), fw - 20, 2)):
            draw_text(cv.buf, cv.w, fx + 10, fy + 24 + j * 17, line, 2, INK)
