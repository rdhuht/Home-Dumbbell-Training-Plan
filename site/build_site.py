"""
Home Dumbbell Training Plan - 静态站点构建器
Home Dumbbell Training Plan - Static site builder

用法:
    python site/build_site.py
输出:
    site/public/  -> 可直接部署到 GitHub Pages
"""

import os
import re
import shutil
import html
import json
import sys

import markdown

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_DIR = os.path.dirname(BASE_DIR)
PUBLIC_DIR = os.path.join(BASE_DIR, "public")

sys.path.insert(0, os.path.join(REPO_DIR, "src"))

from exercise_data import EXERCISES, MUSCLE_LABELS, MUSCLE_ORDER  # noqa: E402
import illustrations  # noqa: E402

# 页面标题 -> 源文件路径
PAGES = [
    ("index", os.path.join(REPO_DIR, "README.md"), "Home Dumbbell Training Plan"),
    ("requirements", os.path.join(REPO_DIR, "docs", "requirements.md"), "需求文档"),
    ("training-guide", os.path.join(REPO_DIR, "docs", "training_guide.md"), "训练指南"),
    ("beginner-plan", os.path.join(REPO_DIR, "plans", "beginner_fullbody_weekly.md"), "新手全身3练"),
    ("intermediate-plan", os.path.join(REPO_DIR, "plans", "intermediate_upper_lower.md"), "进阶上下肢4练"),
]

NAV = [
    ("index.html", "首页", "Home"),
    ("follow.html", "跟练", "Follow"),
    ("beginner-plan.html", "新手3练", "Beginner"),
    ("intermediate-plan.html", "进阶4练", "Intermediate"),
    ("training-guide.html", "训练指南", "Guide"),
    ("requirements.html", "需求文档", "Docs"),
]

CSS = """
:root {
  --bg: #0f1216;
  --panel: #171c22;
  --panel-2: #1e242c;
  --text: #e6e9ee;
  --muted: #9aa5b1;
  --accent: #4ade80;
  --accent-dim: #22c55e;
  --line: #2a323c;
  --radius: 12px;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: "Segoe UI", "PingFang SC", "Microsoft YaHei", system-ui, sans-serif;
  line-height: 1.75;
  -webkit-font-smoothing: antialiased;
}
.wrap { max-width: 980px; margin: 0 auto; padding: 0 20px; }

/* ---------- header ---------- */
header.site {
  border-bottom: 1px solid var(--line);
  background: linear-gradient(180deg, #141a21, #0f1216);
  position: sticky; top: 0; z-index: 50;
  backdrop-filter: blur(8px);
}
.site-inner {
  max-width: 980px; margin: 0 auto; padding: 14px 20px;
  display: flex; align-items: center; gap: 20px; flex-wrap: wrap;
}
.brand { display: flex; align-items: center; gap: 10px; font-weight: 700; font-size: 17px; }
.brand .mark {
  width: 30px; height: 30px; border-radius: 8px;
  background: linear-gradient(135deg, var(--accent), var(--accent-dim));
  display: grid; place-items: center; color: #06240f; font-size: 15px; font-weight: 800;
}
nav.site { display: flex; gap: 4px; margin-left: auto; flex-wrap: wrap; }
nav.site a {
  color: var(--muted); text-decoration: none; font-size: 14px;
  padding: 6px 12px; border-radius: 8px; transition: .15s;
}
nav.site a:hover { color: var(--text); background: var(--panel-2); }
nav.site a.active { color: var(--accent); background: rgba(74,222,128,.10); }

/* ---------- hero ---------- */
.hero { padding: 56px 0 36px; }
.hero h1 { font-size: clamp(28px, 5vw, 42px); margin: 0 0 12px; letter-spacing: -.5px; }
.hero .sub { color: var(--muted); font-size: 17px; max-width: 640px; margin: 0 0 26px; }
.hero .meta { display: flex; gap: 10px; flex-wrap: wrap; }
.tag {
  background: var(--panel-2); border: 1px solid var(--line);
  color: var(--muted); border-radius: 999px; padding: 5px 13px; font-size: 13px;
}

/* ---------- cards ---------- */
.cards { display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(255px, 1fr)); margin: 30px 0; }
.card {
  background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 20px; transition: .18s;
}
.card:hover { border-color: var(--accent-dim); transform: translateY(-2px); }
.card h3 { margin: 0 0 8px; font-size: 17px; }
.card p { margin: 0 0 14px; color: var(--muted); font-size: 14px; }
.card a.btn, .btn {
  display: inline-block; background: var(--accent); color: #06240f; text-decoration: none;
  font-weight: 700; font-size: 14px; padding: 9px 16px; border-radius: 8px; transition: .15s;
}
.card a.btn:hover, .btn:hover { background: var(--accent-dim); }

/* ---------- prose ---------- */
main { padding: 34px 0 70px; }
.prose h1 { font-size: 30px; margin: 0 0 18px; padding-bottom: 12px; border-bottom: 1px solid var(--line); }
.prose h2 { font-size: 21px; margin: 34px 0 12px; color: var(--accent); }
.prose h3 { font-size: 17px; margin: 24px 0 10px; }
.prose p { margin: 0 0 14px; }
.prose ul, .prose ol { padding-left: 22px; margin: 0 0 16px; }
.prose li { margin-bottom: 6px; }
.prose code {
  background: var(--panel-2); border: 1px solid var(--line);
  padding: 2px 6px; border-radius: 5px; font-size: 13px; font-family: Consolas, monospace;
}
.prose pre {
  background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 16px; overflow-x: auto;
}
.prose pre code { background: none; border: none; padding: 0; font-size: 13px; line-height: 1.6; }
.prose blockquote {
  margin: 18px 0; padding: 12px 18px; border-left: 3px solid var(--accent-dim);
  background: var(--panel); border-radius: 0 8px 8px 0; color: var(--muted);
}
.prose table {
  width: 100%; border-collapse: collapse; margin: 18px 0; font-size: 14px;
  display: block; overflow-x: auto;
}
.prose th, .prose td { padding: 10px 12px; border: 1px solid var(--line); text-align: left; }
.prose th { background: var(--panel-2); color: var(--text); font-weight: 600; white-space: nowrap; }
.prose tbody tr:nth-child(even) { background: rgba(255,255,255,.015); }
.prose hr { border: none; border-top: 1px solid var(--line); margin: 26px 0; }
.prose a { color: var(--accent); }

/* ---------- footer ---------- */
footer.site {
  border-top: 1px solid var(--line); padding: 22px 0;
  color: var(--muted); font-size: 13px;
}
footer.site .wrap { display: flex; justify-content: space-between; gap: 14px; flex-wrap: wrap; }

@media (max-width: 640px) {
  .site-inner { padding: 12px 16px; }
  nav.site { margin-left: 0; width: 100%; }
  .hero { padding: 36px 0 24px; }
}
"""


def build_nav(active):
    items = []
    for href, zh, en in NAV:
        cls = ' class="active"' if href == active else ""
        items.append(f'<a href="{href}"{cls}>{zh}</a>')
    return "\n      ".join(items)


def page_template(active, title, body, heading=None, extra_head="", extra_js=""):
    heading_html = f'<h1>{html.escape(heading)}</h1>\n' if heading else ""
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} - 居家哑铃训练计划</title>
<meta name="description" content="居家哑铃训练计划：跟练播放器、动作示意图库、分难度训练方案与渐进超负荷规则。">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="player.css">
{extra_head}
</head>
<body>
<header class="site">
  <div class="site-inner">
    <div class="brand"><span class="mark">DB</span>居家哑铃训练计划</div>
    <nav class="site">
      {build_nav(active)}
    </nav>
  </div>
</header>
<main>
  <div class="wrap">
    <div class="prose">
{heading_html}{body}
    </div>
  </div>
</main>
<footer class="site">
  <div class="wrap">
    <span>Home Dumbbell Training Plan · 居家哑铃训练计划</span>
    <span>GitHub Pages 静态站点</span>
  </div>
</footer>
{extra_js}
</body>
</html>
"""


HOME_BODY = """
<section class="hero">
  <h1>居家哑铃训练计划</h1>
  <p class="sub">面向无健身房条件人群的系统化哑铃训练方案：跟练播放器、动作示意图库、分难度计划与渐进超负荷规则，无需大型器械即可落地执行。</p>
  <div class="meta">
    <span class="tag">新手入门</span>
    <span class="tag">进阶提升</span>
    <span class="tag">全身 / 上下肢分化</span>
    <span class="tag">六大肌群覆盖</span>
  </div>
</section>

<div class="cards">
  <div class="card">
    <h3>跟练模式</h3>
    <p>逐动作推进的计时播放器：示意图 + 要点 + 常见错误，休息倒计时与中文语音播报。</p>
    <a class="btn" href="follow.html">开始跟练</a>
  </div>
  <div class="card">
    <h3>新手全身训练（每周3练）</h3>
    <p>9个动作覆盖全身，单次 40-50 分钟，隔天执行。零基础首选入门路径。</p>
    <a class="btn" href="beginner-plan.html">查看计划</a>
  </div>
  <div class="card">
    <h3>进阶上下肢分化（每周4练）</h3>
    <p>上肢 A/B + 下肢 A/B 四天循环，编排轮转避免动作重复，强度更高。</p>
    <a class="btn" href="intermediate-plan.html">查看计划</a>
  </div>
  <div class="card">
    <h3>训练指南与安全须知</h3>
    <p>器械准备、热身拉伸原则、安全动作要点、饮食与恢复安排。</p>
    <a class="btn" href="training-guide.html">查看指南</a>
  </div>
</div>

<h2>为什么用哑铃？</h2>
<p>哑铃是居家训练中效率最高的自由重量器械：占用空间小、可调重量、单侧动作能修正左右不平衡。整套方案只需要<strong>一对可调节哑铃 + 一张稳固平面（可选）+ 一块瑜伽垫</strong>。</p>

<h2>训练原则</h2>
<ol>
  <li><strong>渐进超负荷</strong>：每 1-2 周尝试增加重量、次数，或减少休息时间。</li>
  <li><strong>动作标准优先</strong>：宁轻勿假，避免借力造成运动损伤。</li>
  <li><strong>训练间隔</strong>：同一肌群训练间隔至少 48 小时，保证修复时间。</li>
  <li><strong>热身与拉伸</strong>：训练前 5-10 分钟动态热身，训练后静态拉伸目标肌群。</li>
</ol>

<h2>安全须知</h2>
<ul>
  <li>训练前充分活动肩、膝、腰椎等关键关节</li>
  <li>大重量动作建议靠近墙面或稳固家具，避免器械失控</li>
  <li>腰部始终保持中立位，俯身动作禁止弓背</li>
  <li>出现关节刺痛立即停止，更换动作或降低重量</li>
</ul>

<h2>如何开始</h2>
<ol>
  <li>健身新手直接查看 <a href="beginner-plan.html">新手周训练计划</a>，按表执行即可。</li>
  <li>进阶用户查看 <a href="intermediate-plan.html">进阶上下肢分化计划</a>。</li>
  <li>训练安全与进阶规则详见 <a href="training-guide.html">训练指南</a>。</li>
  <li>项目背景与设计约束详见 <a href="requirements.html">需求文档</a>。</li>
</ol>

<h2>项目结构</h2>
<pre><code>├── docs/          # 需求文档与训练指南资料
├── src/           # 动作库数据 + 训练计划生成代码
├── plans/         # 现成训练计划文档
└── site/          # 静态站点构建脚本（示意图 / 跟练播放器）</code></pre>

<h2>支持的训练模式</h2>
<ul>
  <li>✅ 跟练播放器（示意图 + 要点 + 语音播报）</li>
  <li>✅ 新手全身训练（每周3练）</li>
  <li>✅ 进阶上下肢分化（每周4练）</li>
  <li>✅ 全动作库覆盖六大肌群</li>
</ul>
"""


# ---------------- 跟练页 ----------------

def _ex_card(ex, level):
    params = ex[level]
    cues = "".join(f"<li>{html.escape(c)}</li>" for c in ex["cues"])
    bad = "".join(f"<li>{html.escape(m)}</li>" for m in ex["mistakes"])
    return f"""
    <div class="ex-card">
      <div class="ex-card-top">
        <div class="ex-card-art">{illustrations.render(ex['art'])}</div>
        <div>
          <h3>{html.escape(ex['name_cn'])}</h3>
          <p class="en">{html.escape(ex['name'])}</p>
          <div class="spec">{html.escape(params)} · 休息 {html.escape(ex['rest'])}</div>
          <div class="spec" style="color:var(--muted);font-weight:400">{html.escape(MUSCLE_LABELS[mg_of(ex)])}</div>
        </div>
      </div>
      <h4 class="wl-subhead">动作要点</h4>
      <ul class="wl-cues">{cues}</ul>
      <h4 class="wl-subhead wl-subhead-bad">常见错误</h4>
      <ul class="wl-mistakes">{bad}</ul>
    </div>"""


def mg_of(ex):
    for mg, items in EXERCISES.items():
        if ex in items:
            return mg
    return "chest"


def _player_data(level):
    """跟练播放器的动作序列（新手全身顺序）"""
    order = [
        ("leg", 0), ("chest", 0), ("back", 0), ("shoulder", 0),
        ("arm", 0), ("arm", 2), ("leg", 1), ("shoulder", 1), ("core", 0),
    ]
    data = []
    for mg, i in order:
        ex = EXERCISES[mg][i]
        data.append({
            "name": ex["name"],
            "name_cn": ex["name_cn"],
            "params": ex[level],
            "rest": ex["rest"],
            "mg": MUSCLE_LABELS[mg],
            "art": illustrations.render(ex["art"]),
            "cues": ex["cues"],
            "mistakes": ex["mistakes"],
        })
    return data


FOLLOW_BODY = """
<section class="hero" style="padding-bottom:20px">
  <h1 style="font-size:32px">跟练模式</h1>
  <p class="sub">逐个动作推进：显示示意图、动作要点与常见错误；组间自动倒计时休息，并支持中文语音播报。适合手机放在旁边，屏幕朝上跟着做。</p>
</section>

<div class="wl" id="wl-player">
  <div class="wl-phase">新手全身 · 每周3练</div>
</div>

<p style="color:var(--muted);font-size:13px">提示：语音播报使用浏览器内置的 Web Speech API。若无声音，请检查系统是否安装了中文语音包；也可直接使用「🔊 语音」按钮手动重播当前动作。</p>

<h2>动作库</h2>
<p style="color:var(--muted)">全部 17 个动作的示意图、要点与易错点。训练中拿不准某个动作时，可在此对照。</p>
"""


def build_follow_body():
    parts = [FOLLOW_BODY]
    for mg in MUSCLE_ORDER:
        items = EXERCISES[mg]
        cards = "".join(_ex_card(ex, "beginner") for ex in items)
        parts.append(f"""
<div class="mg-block">
  <h2>{MUSCLE_LABELS[mg]}</h2>
  <p class="mg-sub">{len(items)} 个动作</p>
</div>
<div class="ex-grid">{cards}</div>""")
    return "\n".join(parts)


def render_md(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    return md.convert(text)


def strip_first_h1(body):
    """去掉 markdown 首个 h1，改由页面统一标题渲染，避免重复标题"""
    return re.sub(r"^<h1[^>]*>.*?</h1>\s*", "", body, count=1, flags=re.DOTALL)


def main():
    if os.path.isdir(PUBLIC_DIR):
        shutil.rmtree(PUBLIC_DIR)
    os.makedirs(PUBLIC_DIR, exist_ok=True)

    # 首页：自定义 hero 内容
    with open(os.path.join(PUBLIC_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(page_template("index.html", "Home Dumbbell Training Plan", HOME_BODY))

    # 跟练页
    data_json = json.dumps(_player_data("beginner"), ensure_ascii=False)
    follow_js = (f'<script>window.WORKOUT_DATA = {data_json};</script>\n'
                 '<script src="player.js"></script>\n'
                 '<script>document.addEventListener("DOMContentLoaded",function(){'
                 'createWorkoutPlayer(document.getElementById("wl-player"),'
                 '"新手全身 · 每周3练");});</script>')
    with open(os.path.join(PUBLIC_DIR, "follow.html"), "w", encoding="utf-8") as f:
        f.write(page_template("follow.html", "跟练", build_follow_body(),
                              heading=None, extra_js=follow_js))

    # 其余页面：保留文档首个 h1 作为页面标题
    for slug, src, title in PAGES:
        if slug == "index":
            continue
        raw = render_md(src)
        m = re.search(r"^<h1[^>]*>(.*?)</h1>", raw, flags=re.DOTALL)
        heading = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else title
        body = strip_first_h1(raw)
        with open(os.path.join(PUBLIC_DIR, f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(page_template(f"{slug}.html", title, body, heading=heading))

    # 静态资源
    with open(os.path.join(PUBLIC_DIR, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    with open(os.path.join(PUBLIC_DIR, "player.css"), "w", encoding="utf-8") as f:
        f.write(open(os.path.join(BASE_DIR, "player.css"), "r", encoding="utf-8").read())
    with open(os.path.join(PUBLIC_DIR, "player.js"), "w", encoding="utf-8") as f:
        f.write(open(os.path.join(BASE_DIR, "player.js"), "r", encoding="utf-8").read())

    # 404
    with open(os.path.join(PUBLIC_DIR, "404.html"), "w", encoding="utf-8") as f:
        f.write(page_template("", "404", """
<h1>404</h1>
<p>页面不存在，请返回 <a href="index.html">首页</a>。</p>
"""))

    print(f"Site built -> {PUBLIC_DIR}")
    for name in sorted(os.listdir(PUBLIC_DIR)):
        print(f"  {name}")


if __name__ == "__main__":
    main()
