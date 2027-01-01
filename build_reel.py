# -*- coding: utf-8 -*-
"""
Build a NotebookLM-style, scene-by-scene Arabic explainer reel for
Amiodarone-Induced Thyrotoxicosis Type 2 (AIT-2).

Outputs (in this folder):
  - amiodarone-ait2-scene-01..09.png    individual scene frames (NotebookLM-style visual explanations)
  - amiodarone-thyrotoxicosis-type-2-ar-poster.jpg         cover image (scene 1)
  - amiodarone-thyrotoxicosis-type-2-ar.mp4             1080x1920 H.264/AAC vertical reel with burned-in Arabic captions
  - amiodarone-thyrotoxicosis-type-2-ar.vtt             WebVTT captions for the <video> player
  - amiodarone-thyrotoxicosis-type-2-ar.srt             SRT captions
  - amiodarone-thyrotoxicosis-type-2-storyboard.md                scene-by-scene documentation (visual + script + duration)
"""
from pathlib import Path
import math, re, subprocess, json
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg
from scenes_data import SCENES

R = Path(__file__).resolve().parent
ASSETS = R / "assets"
W, H = 1080, 1920
BG = "#f7f5f0"
BG2 = "#eeeadf"
CREAM = "#12303a"
GOLD = "#9a7a2e"
GOLD_L = "#e5d6b0"
MUT = "#4d6169"
RED = "#a1443c"
RED_L = "#f3dfdc"
TEAL = "#2d6a6f"
TEAL_L = "#dce9e9"
PANEL = "#fbfaf6"
LINE = "#d9d3c3"
WHITE = "#ffffff"

F_REG = str(ASSETS / "Cairo-Regular.ttf")
F_BOLD = str(ASSETS / "Cairo-Bold.ttf")
F_AMIRI = str(ASSETS / "Amiri-Bold.ttf")
FF = imageio_ffmpeg.get_ffmpeg_exe()


def ft(size, bold=False, amiri=False):
    path = F_AMIRI if amiri else (F_BOLD if bold else F_REG)
    return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)


def wrap(text, font, mw):
    out, line = [], ""
    for word in text.split():
        cand = (line + " " + word).strip()
        if line and font.getlength(cand, direction="rtl", language="ar") > mw:
            out.append(line)
            line = word
        else:
            line = cand
    if line:
        out.append(line)
    return out


def t_center(d, text, cx, y, font, color, mw=None, spacing=10):
    lines = wrap(text, font, mw) if mw else [text]
    for l in lines:
        d.text((cx, y), l, font=font, fill=color, anchor="ma", direction="rtl", language="ar")
        y += font.size + spacing
    return y


def t_right(d, text, x, y, font, color):
    d.text((x, y), l if False else text, font=font, fill=color, anchor="ra", direction="rtl", language="ar")


def t_left(d, text, x, y, font, color):
    d.text((x, y), text, font=font, fill=color, anchor="la", direction="ltr", language="ar")


def pill(d, box, text, font, fill, color, outline=None, radius=22, ltr=False):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=2 if outline else 0)
    # vertically center single line
    ty = (y0 + y1) // 2 - font.size * 0.55
    d.text(((x0 + x1) // 2, ty), text, font=font, fill=color, anchor="ma",
           direction="ltr" if ltr else "rtl", language="en" if ltr else "ar")


def card(d, box, fill=PANEL, outline=LINE, radius=26, width=2):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def arrow(d, x1, y1, x2, y2, color=GOLD, width=6, head=18):
    d.line((x1, y1, x2, y2), fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(ang - 0.5), y2 - head * math.sin(ang - 0.5))
    p2 = (x2 - head * math.cos(ang + 0.5), y2 - head * math.sin(ang + 0.5))
    d.polygon([(x2, y2), p1, p2], fill=color)


def cross(d, cx, cy, r=26, color=RED, width=8):
    d.line((cx - r, cy - r, cx + r, cy + r), fill=color, width=width)
    d.line((cx - r, cy + r, cx + r, cy - r), fill=color, width=width)


def check(d, cx, cy, r=24, color=TEAL, width=7):
    d.line((cx - r, cy, cx - r // 4, cy + r // 2), fill=color, width=width)
    d.line((cx - r // 4, cy + r // 2, cx + r, cy - r // 2), fill=color, width=width)


def thyroid(d, cx, cy, scale=1.0, fill=GOLD_L, outline=GOLD, nodules=False, flow=False):
    """Stylised butterfly-shaped thyroid glyph."""
    s = scale
    left = [(-18, -52), (-62, -86), (-112, -64), (-124, -6), (-102, 62), (-52, 88), (-16, 48), (0, 108)]
    right = [(-x, y) for x, y in left]
    poly_l = [(cx + x * s, cy + y * s) for x, y in left]
    poly_r = [(cx + x * s, cy + y * s) for x, y in right]
    d.polygon(poly_l, fill=fill, outline=outline)
    d.polygon(poly_r, fill=fill, outline=outline)
    d.rounded_rectangle((cx - 22 * s, cy - 56 * s, cx + 22 * s, cy + 60 * s), radius=int(14 * s), fill=fill, outline=outline, width=2)
    if nodules:
        for nx, ny, rr in [(-78, -30, 17), (-82, 34, 13), (74, 10, 19), (60, -48, 12)]:
            d.ellipse((cx + (nx - rr) * s, cy + (ny - rr) * s, cx + (nx + rr) * s, cy + (ny + rr) * s), fill=GOLD, outline=CREAM, width=2)
    if flow:
        # colourful Doppler vessels (increased vascularity)
        for pts in [[(-98, -46), (-68, -12), (-46, 42)], [(98, -40), (62, 4), (44, 54)], [(-104, 22), (-62, 44)], [(102, 26), (64, 50)]]:
            line = [(cx + x * s, cy + y * s) for x, y in pts]
            d.line(line, fill=RED, width=max(3, int(6 * s)), joint="curve")
            for px, py in line:
                d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=RED)
    else:
        # minimal central vessels (hypovascular)
        d.line((cx - 40 * s, cy + 10 * s, cx + 40 * s, cy + 10 * s), fill=LINE, width=3)


def waveform(d, x0, x1, y, amp=42, color=GOLD, spikes=True):
    pts = []
    steps = 60
    for i in range(steps + 1):
        x = x0 + (x1 - x0) * i / steps
        t = i / steps
        if spikes and (0.35 < t < 0.45 or 0.62 < t < 0.72):
            yy = y - amp * math.sin((t % 0.1) / 0.1 * math.pi)
        else:
            yy = y + (3 if amp < 10 else 0)
        pts.append((x, yy))
    d.line(pts, fill=color, width=5, joint="curve")


# ---------- Scene-specific explanatory diagrams (box: x 70..1010, y 530..1130) ----------
BX0, BY0, BX1, BY1 = 70, 530, 1010, 1130


def diagram_intro(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    # Lab result strip
    pill(d, (110, 565, 970, 640), "تحاليل: تي إس إتش منخفض  ·  إف تي فور مرتفع", ft(30, True), WHITE, CREAM, LINE)
    pill(d, (375, 665, 705, 730), "أميودارون", ft(34, True), CREAM, BG)
    arrow(d, 490, 730, 320, 795, GOLD, 6)
    arrow(d, 590, 730, 760, 795, TEAL, 6)
    # Type 1 (right, muted)
    card(d, (545, 800, 940, 1095), WHITE, LINE, 22)
    pill(d, (595, 818, 890, 875), "النوع ١", ft(33, True), BG2, MUT)
    t_center(d, "تضخم + تدفق زايد", 742, 900, ft(29), MUT, 360)
    t_center(d, "تصنيع هرمون من اليود", 742, 965, ft(26), MUT, 360)
    # Type 2 (left, highlighted)
    card(d, (140, 800, 535, 1095), TEAL_L, TEAL, 22, 3)
    pill(d, (190, 818, 485, 875), "النوع ٢ · حالتنا", ft(31, True), TEAL, WHITE)
    t_center(d, "لا تضخم + دوبلر ضعيف", 337, 900, ft(29, True), CREAM, 360)
    t_center(d, "التهاب وتدمير للغدة", 337, 965, ft(27), CREAM, 360)


def diagram_compare(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    mid = 540
    # Right column: AIT-1
    card(d, (mid + 15, BY0 + 22, BX1 - 22, BY1 - 22), WHITE, LINE, 22)
    pill(d, (mid + 85, 570, BX1 - 90, 632), "النوع ١ · تصنيع زايد", ft(30, True), BG2, CREAM)
    thyroid(d, 775, 790, 0.95, GOLD_L, GOLD, nodules=True, flow=True)
    t_center(d, "تدفق دموي زايد (Doppler)", 775, 925, ft(27, True), RED, 400)
    t_center(d, "غدة متضخمة / عُقيدات", 775, 985, ft(26), MUT, 400)
    pill(d, (mid + 65, 1040, BX1 - 70, 1090), "العلاج: مضادات الغدة", ft(26, True), BG2, MUT)
    # Left column: AIT-2 (highlight)
    card(d, (BX0 + 22, BY0 + 22, mid - 15, BY1 - 22), TEAL_L, TEAL, 22, 3)
    pill(d, (BX0 + 90, 570, mid - 90, 632), "النوع ٢ · تدميري", ft(30, True), TEAL, WHITE)
    thyroid(d, 305, 790, 0.82, WHITE, TEAL, nodules=False, flow=False)
    t_center(d, "دوبلر ضعيف أو غائب", 305, 925, ft(27, True), TEAL, 400)
    t_center(d, "غدة طبيعية الحجم", 305, 985, ft(26), CREAM, 400)
    pill(d, (BX0 + 65, 1040, mid - 70, 1090), "العلاج: كورتيزون", ft(26, True), TEAL, WHITE)


def diagram_mechanism(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    # Step 1: iodine load
    pill(d, (760, 570, 970, 625), "١ · الحمل اليودي", ft(26, True), CREAM, BG)
    card(d, (745, 650, 980, 1000), WHITE, LINE, 20)
    t_center(d, "أميودارون", 862, 675, ft(31, True), CREAM, 210)
    for i, (dx, dy) in enumerate([(-45, 110), (0, 135), (45, 110), (-25, 195), (30, 200), (0, 255)]):
        d.ellipse((862 + dx - 15, 760 + dy - 15, 862 + dx + 15, 760 + dy + 15), fill=GOLD, outline=CREAM, width=2)
    t_center(d, "يود ضخم + تأثير سام", 862, 995, ft(23), MUT, 230)
    arrow(d, 740, 825, 640, 825, GOLD, 7, 22)
    # Step 2: inflamed follicle
    pill(d, (425, 570, 660, 625), "٢ · التهاب البصيلة", ft(26, True), RED, WHITE)
    cx, cy = 540, 845
    d.ellipse((cx - 125, cy - 130, cx + 125, cy + 130), fill=WHITE, outline=RED, width=7)
    # crack zigzag
    d.line([(cx - 5, cy - 128), (cx + 22, cy - 70), (cx - 18, cy - 10), (cx + 20, cy + 55), (cx - 5, cy + 128)], fill=RED, width=7)
    for dx, dy in [(-62, -45), (-50, 48), (62, -20), (55, 65), (-15, 88)]:
        d.ellipse((cx + dx - 13, cy + dy - 13, cx + dx + 13, cy + dy + 13), fill=GOLD, outline=CREAM, width=2)
    t_center(d, "تشرّخ وتلف", cx, 1015, ft(25, True), RED, 220)
    arrow(d, 405, 825, 310, 825, RED, 7, 22)
    # Step 3: release into blood
    pill(d, (100, 570, 340, 625), "٣ · تسريب الهرمون", ft(26, True), TEAL, WHITE)
    card(d, (105, 660, 340, 1000), TEAL_L, TEAL, 20)
    d.line((125, 810, 320, 810), fill=TEAL, width=5)
    d.line((125, 880, 320, 880), fill=TEAL, width=5)
    for dx, dy in [(150, -22), (210, 5), (270, -18), (180, 58), (245, 62)]:
        d.ellipse((150 + dx - 14, 810 + dy - 14, 150 + dx + 14, 810 + dy + 14), fill=GOLD, outline=CREAM, width=2)
    t_center(d, "هرمون جاهز يطلع للدم", 222, 995, ft(23), CREAM, 230)
    # Bottom crossed-out synthesis
    pill(d, (175, 1060, 905, 1112), "تصنيع هرمون جديد: لا", ft(29, True), RED_L, RED, RED)
    cross(d, 845, 1086, 16, RED, 5)


def diagram_diagnosis(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    items = [
        (95, 565, 535, 810, "تي إس إتش", "مكبوت", "down"),
        (545, 565, 985, 810, "إف تي فور وثلاثة", "مرتفعة", "up"),
        (95, 830, 535, 1075, "دوبلر الغدة", "تدفق ضعيف · لا تضخم", "flat"),
        (545, 830, 985, 1075, "امتصاص اليود RAIU", "أقل من ١٪", "bar"),
    ]
    for x0, y0, x1, y1, head, sub, kind in items:
        card(d, (x0, y0, x1, y1), WHITE, LINE, 20)
        t_center(d, head, (x0 + x1) // 2, y0 + 20, ft(29, True), CREAM, x1 - x0 - 40)
        cx, cy = (x0 + x1) // 2, y0 + 125
        if kind == "down":
            arrow(d, cx, cy - 30, cx, cy + 40, GOLD, 9, 22)
        elif kind == "up":
            arrow(d, cx, cy + 40, cx, cy - 30, RED, 9, 22)
        elif kind == "flat":
            waveform(d, x0 + 45, x1 - 45, cy, amp=4, color=TEAL, spikes=False)
        else:
            d.rounded_rectangle((cx - 80, cy - 12, cx + 80, cy + 12), radius=8, fill=BG2)
            d.rounded_rectangle((cx - 80, cy - 12, cx - 66, cy + 12), radius=6, fill=GOLD)
        t_center(d, sub, cx, y0 + 190, ft(26), MUT, x1 - x0 - 40)


def diagram_steroids(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    pill(d, (150, 565, 930, 635), "بريدنيزون فموي · ٣٠ إلى ٤٠ ملغ / يوم", ft(33, True), CREAM, BG)
    t_center(d, "وقد تبدأ بجرعة أعلى حسب شدة الحالة", 540, 650, ft(24), MUT, 800)
    # Taper chart
    card(d, (130, 710, 950, 1050), WHITE, LINE, 22)
    ox, oy, ex, ey = 195, 760, 905, 985
    d.line((ox, oy, ox, ey), fill=LINE, width=4)
    d.line((ox, ey, ex, ey), fill=LINE, width=4)
    t_right(d, "الجرعة", ox - 12, 755, ft(24, True), MUT)
    t_right(d, "المدة: شهرين إلى ٣ شهور", ex - 12, oy + 6, ft(22, True), MUT)
    pts = [(ox + 20, oy + 15), (ox + 150, oy + 15), (ox + 230, oy + 80),
           (ox + 360, oy + 80), (ox + 440, oy + 145), (ox + 560, oy + 145),
           (ox + 640, ey - 12)]
    d.line(pts, fill=GOLD, width=9, joint="curve")
    for px, py in pts:
        d.ellipse((px - 8, py - 8, px + 8, py + 8), fill=GOLD, outline=WHITE, width=2)
    t_center(d, "تقليل تدريجي مع عودة التحاليل للطبيعي", 540, 1000, ft(26, True), TEAL, 780)
    pill(d, (255, 1065, 825, 1115), "إيقاف مفاجئ غير مطلوب", ft(28, True), RED_L, RED, RED)
    cross(d, 290, 1090, 15, RED, 5)


def heart_icon(d, cx, cy, s=1.0, color=RED):
    pts = []
    for i in range(40):
        t = i / 39 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * 4.2 * s, cy + y * 4.2 * s))
    d.polygon(pts, fill=color)
    # ECG line
    d.line([(cx - 46 * s, cy), (cx - 24 * s, cy), (cx - 14 * s, cy - 18 * s),
            (cx - 2 * s, cy + 20 * s), (cx + 10 * s, cy - 8 * s), (cx + 20 * s, cy),
            (cx + 46 * s, cy)], fill=WHITE, width=max(3, int(4 * s)))


def diagram_withdrawal(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    pill(d, (265, 562, 815, 630), "هل يُوقف الأميودارون؟", ft(34, True), CREAM, BG)
    arrow(d, 540, 632, 540, 680, GOLD, 6)
    arrow(d, 475, 680, 330, 720, TEAL, 6)
    arrow(d, 605, 680, 750, 720, RED, 6)
    # Yes branch
    card(d, (100, 725, 520, 985), TEAL_L, TEAL, 20, 3)
    pill(d, (150, 742, 470, 795), "نعم · لو الحالة مستقرة", ft(27, True), TEAL, WHITE)
    heart_icon(d, 310, 868, 0.85, RED)
    t_center(d, "إيقاف بالتنسيق مع أخصائي القلب", 310, 922, ft(24, True), CREAM, 390)
    # No branch
    card(d, (560, 725, 980, 985), RED_L, RED, 20, 3)
    pill(d, (610, 742, 930, 795), "لا · خطر على النظم", ft(27, True), RED, WHITE)
    heart_icon(d, 770, 868, 0.85, MUT)
    t_center(d, "الاستمرار بقرار القلب", 770, 922, ft(24, True), CREAM, 390)
    pill(d, (130, 1015, 950, 1100), "عمر نصفي طويل، فالإيقاف لا يغيّر التحاليل فورًا · لا تُوقفه من نفسك", ft(25, True), WHITE, CREAM, GOLD)


def diagram_thionamide(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    card(d, (100, 560, 980, 855), WHITE, LINE, 22)
    pill(d, (145, 585, 445, 650), "ميثيمازول", ft(32, True), BG2, CREAM)
    arrow(d, 455, 618, 595, 618, MUT, 6)
    pill(d, (605, 585, 935, 650), "تصنيع هرمون جديد", ft(28, True), BG2, MUT)
    cross(d, 770, 745, 34, RED, 9)
    t_center(d, "النوع ٢ مش بتصنيع جديد، فالميثيمازول غالبًا غير فعّال منفردًا", 540, 785, ft(26, True), RED, 840)
    # Mixed case
    card(d, (100, 880, 980, 1105), TEAL_L, TEAL, 22, 3)
    pill(d, (275, 900, 805, 960), "لكن في الحالة المختلطة", ft(31, True), TEAL, WHITE)
    pill(d, (130, 995, 365, 1060), "ميثيمازول", ft(26, True), WHITE, CREAM, LINE)
    t_center(d, "+", 395, 995, ft(34, True), TEAL)
    pill(d, (425, 995, 655, 1060), "بيركلورات", ft(26, True), WHITE, CREAM, LINE)
    t_center(d, "+", 685, 995, ft(34, True), TEAL)
    pill(d, (715, 995, 950, 1060), "كورتيزون", ft(26, True), TEAL, WHITE)


def diagram_surgery(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    pill(d, (295, 560, 785, 620), "العلاج الدوائي (ستيرويد)", ft(29, True), CREAM, BG)
    arrow(d, 540, 622, 540, 672, GOLD, 6)
    pill(d, (370, 675, 710, 735), "هل هناك استجابة؟", ft(30, True), GOLD, WHITE, GOLD)
    arrow(d, 460, 735, 300, 785, TEAL, 6)
    arrow(d, 620, 735, 780, 785, RED, 6)
    card(d, (100, 790, 500, 975), TEAL_L, TEAL, 20)
    pill(d, (155, 808, 445, 862), "نعم", ft(29, True), TEAL, WHITE)
    t_center(d, "متابعة وتقليل الجرعة", 300, 885, ft(26, True), CREAM, 370)
    card(d, (560, 790, 980, 975), RED_L, RED, 20, 3)
    pill(d, (615, 808, 925, 862), "لا / تدهور قلبي", ft(27, True), RED, WHITE)
    t_center(d, "استئصال الغدة كليًا", 770, 885, ft(27, True), CREAM, 385)
    pill(d, (115, 1005, 965, 1060), "التحضير: ضبط الهرمون · حاصرات بيتا · يوديوم حسب التقدير", ft(25, True), WHITE, CREAM, LINE)
    pill(d, (175, 1070, 905, 1118), "فريق مشترك: غدد + قلب + جراحة + تخدير", ft(25, True), GOLD_L, CREAM)


def diagram_summary(d):
    card(d, (BX0, BY0, BX1, BY1), BG2)
    rows = [
        ("١", "كورتيزون فموي", "بريدنيزون ٣٠ إلى ٤٠ ملغ/يوم ثم تقليل تدريجي", TEAL, TEAL_L),
        ("٢", "إيقاف الأميودارون", "فقط لما يكون آمنًا قلبيًا وبالتنسيق مع القلب", GOLD, GOLD_L),
        ("٣", "جراحة عند العناد", "استئصال كلي للغدة في الشديد أو غير المستجيب", RED, RED_L),
    ]
    y = 550
    for num, head, sub, col, bg in rows:
        card(d, (110, y, 970, y + 145), WHITE, LINE, 20)
        d.ellipse((125, y + 20, 225, y + 120), fill=col)
        d.text((175, y + 70), num, font=ft(48, True), fill=WHITE, anchor="mm")
        t_right(d, head, 945, y + 14, ft(31, True), CREAM)
        t_right(d, sub, 945, y + 76, ft(24), MUT)
        y += 162
    pill(d, (150, 1045, 930, 1105), "د. محمود يونس · استشاري الغدد الصماء والسكر · كفر الشيخ", ft(25, True), CREAM, BG)


DIAGRAMS = {
    "intro": diagram_intro, "compare": diagram_compare, "mechanism": diagram_mechanism,
    "diagnosis": diagram_diagnosis, "steroids": diagram_steroids, "withdrawal": diagram_withdrawal,
    "thionamide": diagram_thionamide, "surgery": diagram_surgery, "summary": diagram_summary,
}


def render_scene(s):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # header
    d.rectangle((0, 0, W, 14), fill=GOLD)
    d.ellipse((800, -190, 1330, 340), fill=BG2)
    d.line((74, 118, W - 74, 118), fill=LINE, width=2)
    t_right(d, "د. محمود يونس", W - 78, 52, ft(35, True), CREAM)
    t_left(d, "توعية طبية", 78, 60, ft(27), GOLD)
    # scene badge
    pill(d, (W // 2 - 92, 165, W // 2 + 92, 225), f"{s['id']:02d} / {len(SCENES):02d}", ft(27, True), GOLD, BG, radius=30, ltr=True)
    t_center(d, s["tag"], W // 2, 258, ft(32, True), GOLD, 900)
    # title (max 2 lines)
    title_f = ft(58, True)
    t_center(d, s["title"], W // 2, 322, title_f, CREAM, 940, spacing=12)
    # diagram
    DIAGRAMS[s["visual"]](d)
    # explanation card
    card(d, (70, 1160, 1010, 1450), PANEL, GOLD, 24, 2)
    pill(d, (110, 1180, 275, 1232), "الشرح", ft(27, True), GOLD, WHITE, radius=16)
    y = t_center(d, s["explain"], W // 2, 1255, ft(33), CREAM, 860, spacing=16)
    # footer
    d.line((75, 1695, W - 75, 1695), fill=LINE, width=2)
    t_center(d, "التوعية لا تغني عن التقييم الطبي", W // 2, 1725, ft(25), MUT, 900)
    bx, by, bw = 78, 1825, W - 156
    d.rounded_rectangle((bx, by, bx + bw, by + 12), radius=6, fill=LINE)
    d.rounded_rectangle((bx, by, bx + int(bw * s["id"] / len(SCENES)), by + 12), radius=6, fill=GOLD)
    return im


def duration(path):
    p = subprocess.run([FF, "-i", str(path)], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", p.stderr)
    if not m:
        raise RuntimeError(p.stderr[-2000:])
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def stamp(t, ass=False):
    cs = round(t * (100 if ass else 1000))
    h = cs // (360000 if ass else 3600000)
    cs %= 360000 if ass else 3600000
    mi = cs // (6000 if ass else 60000)
    cs %= 6000 if ass else 60000
    ss = cs // (100 if ass else 1000)
    sub = cs % (100 if ass else 1000)
    return f"{h}:{mi:02d}:{ss:02d}.{sub:02d}" if ass else f"{h:02d}:{mi:02d}:{ss:02d},{sub:03d}"


def split_cues(text, limit=46):
    """Split narration into short Arabic caption phrases at punctuation/word boundaries."""
    units = []
    for u in re.split(r"(?<=[.؟!،:])\s+", text.replace("\n", " ")):
        u = u.strip()
        if not u:
            continue
        if len(u) <= limit:
            units.append(u)
            continue
        cur = ""
        for w in u.split():
            if cur and len(cur + " " + w) > limit:
                units.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        if cur:
            units.append(cur)
    return units


def asswrap(t, lim=42):
    words, lines, cur = t.split(), [], ""
    for w in words:
        q = (cur + " " + w).strip()
        if cur and len(q) > lim:
            lines.append(cur)
            cur = w
        else:
            cur = q
    if cur:
        lines.append(cur)
    return r"\N".join(lines)


def main():
    GAP = 0.35
    scene_durs, audio_files, storyboard = [], [], []
    for s in SCENES:
        im = render_scene(s)
        p = R / f"amiodarone-ait2-scene-{s['id']:02d}.png"
        im.save(p, optimize=True)
        v = R / "voice" / f"scene-{s['id']:02d}.mp3"
        d = duration(v)
        scene_durs.append(d)
        audio_files.append(v)
        storyboard.append((s, d))
        print(f"scene {s['id']:02d}: {d:.2f}s  {p.name}")

    # poster
    Image.open(R / "amiodarone-ait2-scene-01.png").save(R / "amiodarone-thyrotoxicosis-type-2-ar-poster.jpg", quality=92, optimize=True)

    # concatenate speech audio with short silences
    cmd = [FF, "-y"]
    for i, v in enumerate(audio_files):
        cmd += ["-i", str(v)]
    sil = R / "silence.mp3"
    subprocess.run([FF, "-y", "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=mono", "-t", f"{GAP}", "-c:a", "libmp3lame", "-q:a", "9", str(sil)], capture_output=True)
    for i in range(len(audio_files) - 1):
        cmd += ["-i", str(sil)]
    parts, cursor = [], 0.0
    for i, d in enumerate(scene_durs):
        parts.append(f"[{i}:a]adelay={int(cursor*1000)}|{int(cursor*1000)}[a{i}]")
        cursor += d + GAP
    total = cursor - GAP
    labels = "".join(f"[a{i}]" for i in range(len(audio_files)))
    cmd += ["-filter_complex", ";".join(parts) + f";{labels}amix=inputs={len(audio_files)}:duration=longest:normalize=0,atrim=0:{total:.3f}[aout]",
            "-map", "[aout]", "-c:a", "pcm_s16le", str(R / "narration.wav")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:])
        raise SystemExit(r.returncode)

    # captions (ASS burned-in + VTT/SRT sidecars), timed to exact per-scene audio
    cues = []
    t0 = 0.0
    for s, d in zip(SCENES, scene_durs):
        units = split_cues(s["voice"])
        weights = [max(14, len(u)) for u in units]
        span = d - 0.10
        c = t0
        for u, w in zip(units, weights):
            dur = span * w / sum(weights)
            cues.append((c, c + dur, u))
            c += dur
        t0 += d + GAP

    vtt = ["WEBVTT", ""]
    srt = []
    ev = []
    for i, (st, en, u) in enumerate(cues, 1):
        vtt.append(f"{stamp(st,True).replace('.',',')} --> {stamp(en,True).replace('.',',')}")
        vtt.append(u)
        vtt.append("")
        srt.append(f"{i}\n{stamp(st)} --> {stamp(en)}\n{u}\n")
        ev.append(f"Dialogue: 0,{stamp(st,True)},{stamp(en,True)},Default,,0,0,0,,{asswrap(u)}")
    (R / "amiodarone-thyrotoxicosis-type-2-ar.vtt").write_text("\n".join(vtt), encoding="utf-8")
    (R / "amiodarone-thyrotoxicosis-type-2-ar.srt").write_text("\ufeff" + "\n".join(srt), encoding="utf-8")
    ass_head = """[Script Info]
Title: AIT-2 - Arabic Reel Captions
ScriptType: v4.00+
WrapStyle: 0
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Cairo,36,&H003A3012,&H003A3012,&H00F0F5F7,&H90F0F5F7,0,0,0,0,100,100,0,0,3,10,0,2,70,70,290,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    (R / "amiodarone-thyrotoxicosis-type-2-ar.ass").write_text(ass_head + "\n".join(ev) + "\n", encoding="utf-8")

    # assemble video: each image shown for its exact narration duration + gap
    cmd = [FF, "-y"]
    for i, d in enumerate(scene_durs):
        cmd += ["-loop", "1", "-framerate", "30", "-t", f"{d + GAP:.5f}", "-i", str(R / f"amiodarone-ait2-scene-{i+1:02d}.png")]
    cmd += ["-i", str(R / "narration.wav")]
    chain = "".join(f"[{i}:v]" for i in range(len(SCENES)))
    filt = f"{chain}concat=n={len(SCENES)}:v=1:a=0,setsar=1,subtitles='{R}/amiodarone-thyrotoxicosis-type-2-ar.ass'[v]"
    cmd += ["-filter_complex", filt, "-map", "[v]", "-map", f"{len(SCENES)}:a:0",
            "-t", f"{total:.3f}", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "22",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(R / "amiodarone-thyrotoxicosis-type-2-ar.mp4")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-4000:])
        raise SystemExit(r.returncode)

    # storyboard documentation
    lines = [
        "# AIT-2 Arabic Reel — Scene-by-Scene Storyboard",
        "",
        "NotebookLM-style explainer: one clinical idea per scene, with a dedicated visual diagram,",
        "on-screen Arabic explanation, Egyptian Arabic male narration, and synced Arabic captions.",
        "",
        f"Format: 1080×1920 vertical · H.264/AAC · {len(SCENES)} scenes · {total:.1f} seconds · voice: Egyptian Arabic male",
        "",
    ]
    for s, d in storyboard:
        lines += [
            f"## Scene {s['id']:02d} — {s['tag']} ({d:.1f}s)",
            f"- **On-screen headline:** {s['title']}",
            f"- **Visual explanation:** `{s['visual']}` diagram (see `amiodarone-ait2-scene-{s['id']:02d}.png`)",
            f"- **On-screen explanation:** {s['explain']}",
            f"- **Narration (Egyptian Arabic):** {s['voice']}",
            "",
        ]
    (R / "amiodarone-thyrotoxicosis-type-2-storyboard.md").write_text("\n".join(lines), encoding="utf-8")
    (R / "amiodarone-thyrotoxicosis-type-2-reel-script-ar.txt").write_text(
        "سكري/تسمم الغدة بالأميودارون من النوع الثاني — نص الريل باللهجة المصرية\n\n" +
        "\n\n".join(f"[{s['id']:02d}] {s['tag']}\n{s['voice']}" for s in SCENES), encoding="utf-8")
    print(f"DONE duration={total:.1f}s scenes={len(SCENES)} cues={len(cues)} mp4={(R/'amiodarone-thyrotoxicosis-type-2-ar.mp4').stat().st_size} bytes")


if __name__ == "__main__":
    main()
