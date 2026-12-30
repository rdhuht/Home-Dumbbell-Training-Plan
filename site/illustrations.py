"""
Home Dumbbell Training Plan - 动作示意图（SVG 生成）
Home Dumbbell Training Plan - Exercise illustrations (SVG)

为每个动作生成简笔示意图：骨架姿态 + 哑铃 + 运动路径箭头 + 起止位置。
纯 SVG，无外部依赖，可直接嵌入 HTML。
"""

import math

# 配色
INK = "#e6e9ee"
BODY = "#8b97a6"
DUMB = "#4ade80"
PATH = "#f0a020"
ACCENT = "#38bdf8"

VIEW = (200, 200)


def _svg(body):
    return (
        f'<svg viewBox="0 0 {VIEW[0]} {VIEW[1]}" xmlns="http://www.w3.org/2000/svg" '
        f'class="ex-art" role="img" aria-hidden="true">{body}</svg>'
    )


def _dumbbell(x, y, w=30, h=7, angle=0, color=DUMB):
    """哑铃：横杆 + 两侧配重片"""
    import math as _m
    r = _m.radians(angle)
    x1, y1 = x - w / 2, y
    x2, y2 = x + w / 2, y
    dx, dy = x2 - x1, y2 - y1
    L = _m.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    p1 = (x1 + px * 2.2, y1 + py * 2.2)
    p2 = (x2 + px * 2.2, y2 + py * 2.2)
    p3 = (x2 - px * 2.2, y2 - py * 2.2)
    p4 = (x1 - px * 2.2, y1 - py * 2.2)
    # 配重片（垂直于杆）
    def plate(cx, cy, hw, hh):
        return (f'<rect x="{cx - hw / 2:.1f}" y="{cy - hh / 2:.1f}" width="{hw:.1f}" '
                f'height="{hh:.1f}" rx="2" fill="{color}" opacity=".85"/>')
    return (
        f'<g transform="rotate({angle:.1f} {x:.1f} {y:.1f})">'
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
        f'{plate(x1 - ux * 3, y1 - uy * 3, 5, 15)}'
        f'{plate(x2 + ux * 3, y2 + uy * 3, 5, 15)}'
        f'{plate(x1 - ux * 8, y1 - uy * 8, 3.5, 11)}'
        f'{plate(x2 + ux * 8, y2 + uy * 8, 3.5, 11)}'
        f'</g>'
    )


def _head(cx, cy, r=9, color=BODY):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'


def _limb(pts, color=BODY, w=4.5):
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def _ground(y=178):
    return f'<line x1="16" y1="{y}" x2="184" y2="{y}" stroke="{BODY}" stroke-width="2" opacity=".35"/>'


def _bench(x=60, y=140, w=80, h=7):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" '
            f'fill="{BODY}" opacity=".55"/>'
            f'<line x1="{x + 10}" y1="{y + h}" x2="{x + 10}" y2="{y + 32}" '
            f'stroke="{BODY}" stroke-width="3" opacity=".5"/>'
            f'<line x1="{x + w - 10}" y1="{y + h}" x2="{x + w - 10}" y2="{y + 32}" '
            f'stroke="{BODY}" stroke-width="3" opacity=".5"/>')


def _arrow(x1, y1, x2, y2, color=PATH, dash=True, label=None, lpos=None):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    hx, hy = x2 - 9 * math.cos(math.radians(ang)), y2 - 9 * math.sin(math.radians(ang))
    head = (f'<path d="M {hx:.1f} {hy:.1f} L {hx + 6 * math.cos(math.radians(ang - 150)):.1f} '
            f'{hy + 6 * math.sin(math.radians(ang - 150)):.1f} L '
            f'{hx + 6 * math.cos(math.radians(ang + 150)):.1f} '
            f'{hy + 6 * math.sin(math.radians(ang + 150)):.1f} Z" fill="{color}"/>')
    dashattr = ' stroke-dasharray="5 4"' if dash else ""
    lbl = ""
    if label:
        lx, ly = lpos if lpos else ((x1 + x2) / 2, (y1 + y2) / 2 - 5)
        lbl = f'<text x="{lx:.1f}" y="{ly:.1f}" fill="{color}" ' \
              f'font-size="9.5" text-anchor="middle">{label}</text>'
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="1.8" marker-end="none"{dashattr} '
            f'opacity=".9"/>{head}{lbl}')


def _ghost(pts, color=ACCENT):
    """起始姿态虚影（接受点列表或已构造的 path d 字符串）"""
    if isinstance(pts, str):
        d = pts
    else:
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.6" '
            f'stroke-dasharray="4 4" stroke-linecap="round" opacity=".65"/>')


# ---------------- 各动作示意图 ----------------

def bench_press():
    """仰卧卧推：躯干水平躺在长凳上，双臂在胸侧推举"""
    bench = (f'<rect x="46" y="132" width="108" height="8" rx="3" fill="{BODY}" opacity=".6"/>'
             f'<line x1="58" y1="140" x2="58" y2="172" stroke="{BODY}" stroke-width="3" opacity=".5"/>'
             f'<line x1="142" y1="140" x2="142" y2="172" stroke="{BODY}" stroke-width="3" opacity=".5"/>')
    torso = _limb([(72, 126), (104, 122)], w=7)
    head = _head(64, 122, 10)
    leg = _limb([(104, 122), (132, 118), (146, 140)], w=5)
    arm_low = [(84, 124), (92, 140), (96, 146)]
    dumb_low = _dumbbell(96, 150, 28, angle=0)
    arm_up = [(84, 124), (90, 104), (90, 98)]
    dumb_up = _dumbbell(90, 92, 28, angle=0)
    body = (
        f'{bench}{_ground(178)}'
        f'{torso}{head}{leg}'
        f'<text x="66" y="154" fill="{BODY}" font-size="9" text-anchor="middle">头</text>'
        f'{_ghost(arm_low)}'
        f'{_limb(arm_up)}{dumb_up}'
        f'{_arrow(97, 146, 91, 96, label="推起", lpos=(134, 100))}'
        f'{dumb_low}'
        f'<text x="150" y="60" fill="{ACCENT}" font-size="10" text-anchor="middle">肩胛后缩</text>'
    )
    return _svg(body)


def incline_press():
    """上斜卧推：靠背 30-45 度"""
    back = (f'<line x1="56" y1="150" x2="104" y2="104" stroke="{BODY}" stroke-width="7" '
            f'stroke-linecap="round" opacity=".75"/>')
    bench = (f'<rect x="96" y="140" width="60" height="7" rx="3" fill="{BODY}" opacity=".5"/>')
    torso = _limb([(92, 112), (74, 132)], w=6)
    head = _head(98, 103, 9)
    arm_up = [(92, 118), (86, 100), (86, 95)]
    dumb_up = _dumbbell(86, 89, 26)
    arm_low = [(92, 118), (80, 128), (78, 132)]
    dumb_low = _dumbbell(78, 136, 26)
    body = (
        f'{bench}{_ground(178)}'
        f'{back}'
        f'{torso}{head}'
        f'{_limb([(74, 132), (96, 142), (110, 150)], w=5)}'
        f'{_ghost(arm_low)}'
        f'{_limb(arm_up)}{dumb_up}'
        f'{dumb_low}'
        f'{_arrow(96, 96, 88, 84, dash=False)}'
        f'<text x="34" y="116" fill="{ACCENT}" font-size="10" text-anchor="middle">30-45°</text>'
        f'<text x="158" y="62" fill="{ACCENT}" font-size="10" text-anchor="middle">专注上胸</text>'
    )
    return _svg(body)


def fly():
    """哑铃飞鸟：仰卧，手臂在胸两侧划弧"""
    bench = (f'<rect x="48" y="134" width="104" height="8" rx="3" fill="{BODY}" opacity=".6"/>'
             f'<line x1="60" y1="142" x2="60" y2="172" stroke="{BODY}" stroke-width="3" opacity=".5"/>'
             f'<line x1="140" y1="142" x2="140" y2="172" stroke="{BODY}" stroke-width="3" opacity=".5"/>')
    torso = _limb([(74, 128), (104, 124)], w=7)
    head = _head(66, 124, 10)
    leg = _limb([(104, 124), (132, 120), (146, 142)], w=5)
    arm_closed = [(84, 126), (96, 116)]
    dumb_closed = _dumbbell(96, 112, 26)
    arm_open = [(84, 126), (70, 132)]
    dumb_open = _dumbbell(62, 134, 26, angle=-14)
    body = (
        f'{bench}{_ground(178)}'
        f'{torso}{head}{leg}'
        f'{_ghost(arm_open)}'
        f'{_limb(arm_closed)}{dumb_closed}'
        f'{dumb_open}'
        f'{_arrow(72, 130, 90, 118, dash=False, label="弧线", lpos=(64, 106))}'
        f'<text x="150" y="72" fill="{ACCENT}" font-size="10" text-anchor="middle">肘微屈固定</text>'
    )
    return _svg(body)


def bent_row():
    body = (
        f'{_ground(178)}'
        f'{_limb([(86, 92), (100, 104)])}'   # 躯干（俯身）
        f'{_head(80, 86)}'
        f'{_limb([(100, 104), (118, 138), (126, 150)])}'  # 腿
        f'{_limb([(94, 100), (104, 122), (110, 134)])}'  # 手臂下放
        f'{_limb([(94, 100), (108, 92)])}'                # 手臂拉起
        f'{_dumbbell(112, 88, 28, angle=-20)}'
        f'{_arrow(108, 120, 112, 94, label="后拉", lpos=(138, 112))}'
        f'<text x="152" y="58" fill="{ACCENT}" font-size="10" text-anchor="middle">背部中立</text>'
    )
    return _svg(body)


def single_row():
    body = (
        f'{_ground(178)}'
        f'<rect x="120" y="140" width="34" height="7" rx="3" fill="{BODY}" opacity=".5"/>'
        f'{_limb([(92, 94), (108, 112)])}'
        f'{_head(86, 88)}'
        f'{_limb([(108, 112), (120, 138), (128, 152)])}'
        f'{_limb([(104, 116), (118, 138)])}'   # 支撑臂
        f'{_limb([(96, 100), (86, 116)])}'
        f'{_dumbbell(84, 120, 26, angle=20)}'
        f'{_arrow(86, 118, 92, 102, label="上拉", lpos=(62, 116))}'
        f'<text x="152" y="66" fill="{ACCENT}" font-size="10" text-anchor="middle">躯干不转</text>'
    )
    return _svg(body)


def shrug():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 104), (100, 140)])}'
        f'{_head(100, 94)}'
        f'{_limb([(100, 110), (84, 118)])}'
        f'{_limb([(100, 110), (116, 118)])}'
        f'{_dumbbell(82, 120, 26)}'
        f'{_dumbbell(118, 120, 26)}'
        f'{_arrow(100, 82, 100, 62, label="耸肩")}'
        f'<text x="152" y="72" fill="{ACCENT}" font-size="10" text-anchor="middle">垂直上移</text>'
    )
    return _svg(body)


def shoulder_press():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 104), (100, 144)])}'
        f'{_head(100, 94)}'
        f'{_limb([(100, 108), (84, 122)])}'
        f'{_limb([(100, 108), (116, 122)])}'
        f'{_dumbbell(82, 124, 24)}'
        f'{_dumbbell(118, 124, 24)}'
        f'{_arrow(84, 120, 92, 70, label="上推", lpos=(62, 88))}'
        f'{_arrow(116, 120, 108, 70)}'
        f'<text x="152" y="62" fill="{ACCENT}" font-size="10" text-anchor="middle">前臂垂直</text>'
    )
    return _svg(body)


def lateral_raise():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 104), (100, 144)])}'
        f'{_head(100, 94)}'
        f'{_limb([(100, 110), (84, 112)])}'
        f'{_ghost([(100, 110), (74, 110)])}'
        f'{_limb([(100, 110), (64, 102)])}'
        f'{_dumbbell(60, 102, 24)}'
        f'{_arrow(78, 106, 60, 100, label="外展", lpos=(68, 84))}'
        f'<text x="152" y="62" fill="{ACCENT}" font-size="10" text-anchor="middle">抬至水平</text>'
    )
    return _svg(body)


def front_raise():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 104), (100, 144)])}'
        f'{_head(100, 94)}'
        f'{_limb([(100, 110), (86, 112)])}'
        f'{_limb([(100, 110), (72, 104)])}'
        f'{_dumbbell(68, 104, 24)}'
        f'{_arrow(82, 106, 68, 102, label="前抬", lpos=(70, 82))}'
        f'<text x="152" y="62" fill="{ACCENT}" font-size="10" text-anchor="middle">掌心相对</text>'
    )
    return _svg(body)


def curl():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 104), (100, 144)])}'
        f'{_head(100, 94)}'
        f'{_limb([(100, 110), (86, 116)])}'
        f'{_ghost([(100, 118), (88, 136)])}'
        f'{_limb([(100, 110), (92, 96)])}'
        f'{_dumbbell(92, 90, 24)}'
        f'{_arrow(86, 134, 92, 98, label="上屈", lpos=(118, 122))}'
        f'<text x="152" y="70" fill="{ACCENT}" font-size="10" text-anchor="middle">肘部固定</text>'
    )
    return _svg(body)


def hammer_curl():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 104), (100, 144)])}'
        f'{_head(100, 94)}'
        f'{_limb([(100, 110), (86, 116)])}'
        f'{_ghost([(100, 118), (88, 136)])}'
        f'{_limb([(100, 110), (92, 96)])}'
        f'{_dumbbell(92, 90, 24)}'
        f'<text x="92" y="76" fill="{INK}" font-size="12" text-anchor="middle">▮▮</text>'
        f'{_arrow(86, 134, 92, 98, label="中立握", lpos=(120, 128))}'
    )
    return _svg(body)


def overhead_ext():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 106), (100, 144)])}'
        f'{_head(100, 96)}'
        f'{_limb([(100, 112), (90, 96)])}'
        f'{_ghost([(100, 112), (92, 76)])}'
        f'{_limb([(100, 112), (96, 74)])}'
        f'{_dumbbell(96, 66, 24)}'
        f'{_arrow(102, 76, 102, 98, label="下放", lpos=(132, 88))}'
        f'<text x="152" y="58" fill="{ACCENT}" font-size="10" text-anchor="middle">上臂贴耳</text>'
    )
    return _svg(body)


def goblet_squat():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 100), (100, 136)])}'
        f'{_head(100, 90)}'
        f'{_ghost([(100, 100), (100, 136)])}'
        f'{_limb([(100, 100), (100, 130)])}'
        f'{_limb([(100, 126), (88, 146), (84, 156)])}'
        f'{_limb([(100, 126), (112, 146), (116, 156)])}'
        f'{_limb([(100, 106), (92, 118)])}'
        f'{_dumbbell(96, 112, 22)}'
        f'{_arrow(128, 96, 128, 132, label="下蹲", lpos=(152, 112))}'
        f'<text x="42" y="118" fill="{ACCENT}" font-size="10" text-anchor="middle">膝对脚尖</text>'
    )
    return _svg(body)


def rd():
    body = (
        f'{_ground(178)}'
        f'{_ghost([(96, 96), (108, 122)])}'
        f'{_limb([(96, 96), (84, 112)])}'
        f'{_head(90, 90)}'
        f'{_limb([(96, 100), (86, 126), (90, 152)])}'
        f'{_limb([(96, 100), (84, 128)])}'
        f'{_dumbbell(84, 132, 26)}'
        f'{_arrow(126, 96, 122, 134, label="髋后移", lpos=(150, 112))}'
        f'<text x="150" y="66" fill="{ACCENT}" font-size="10" text-anchor="middle">脊柱中立</text>'
    )
    return _svg(body)


def reverse_lunge():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 100), (100, 128)])}'
        f'{_head(100, 90)}'
        f'{_limb([(100, 126), (86, 144), (82, 154)])}'
        f'{_limb([(100, 126), (116, 142), (120, 152)])}'
        f'{_limb([(100, 104), (92, 116)])}'
        f'{_dumbbell(94, 116, 22)}'
        f'{_arrow(138, 118, 138, 154, label="后撤", lpos=(162, 134))}'
        f'<text x="40" y="116" fill="{ACCENT}" font-size="10" text-anchor="middle">前膝不越界</text>'
    )
    return _svg(body)


def plank():
    body = (
        f'{_ground(178)}'
        f'{_limb([(66, 140), (140, 140)])}'
        f'{_head(60, 140)}'
        f'{_limb([(78, 140), (78, 168)])}'
        f'{_limb([(128, 140), (132, 168)])}'
        f'{_dumbbell(78, 172, 26)}'
        f'<line x1="60" y1="128" x2="140" y2="128" stroke="{ACCENT}" stroke-width="1.2" '
        f'stroke-dasharray="4 3" opacity=".8"/>'
        f'<text x="100" y="120" fill="{ACCENT}" font-size="9" text-anchor="middle">肩-髋-踝一线</text>'
        f'<text x="158" y="70" fill="{PATH}" font-size="10" text-anchor="middle">收紧核心</text>'
    )
    return _svg(body)


def russian_twist():
    body = (
        f'{_ground(178)}'
        f'{_limb([(100, 108), (108, 142)])}'
        f'{_head(98, 98)}'
        f'{_limb([(104, 126), (86, 146), (80, 156)])}'
        f'{_limb([(102, 116), (92, 124)])}'
        f'{_dumbbell(92, 124, 24)}'
        f'{_arrow(124, 128, 100, 118, dash=False, label="转体", lpos=(140, 140))}'
        f'<text x="150" y="82" fill="{ACCENT}" font-size="10" text-anchor="middle">后倾45°</text>'
    )
    return _svg(body)


ART = {
    "bench_press": bench_press,
    "incline_press": incline_press,
    "fly": fly,
    "bent_row": bent_row,
    "single_row": single_row,
    "shrug": shrug,
    "shoulder_press": shoulder_press,
    "lateral_raise": lateral_raise,
    "front_raise": front_raise,
    "curl": curl,
    "hammer_curl": hammer_curl,
    "overhead_ext": overhead_ext,
    "goblet_squat": goblet_squat,
    "rd": rd,
    "reverse_lunge": reverse_lunge,
    "plank": plank,
    "russian_twist": russian_twist,
}


def render(key):
    """按 key 返回 SVG 字符串"""
    fn = ART.get(key)
    return fn() if fn else _svg(f'<text x="100" y="100" fill="{INK}" font-size="12" '
                              f'text-anchor="middle">无示意图</text>')
