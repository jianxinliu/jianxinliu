#!/usr/bin/env python3
"""生成主页头图：深色 / 浅色两版 SVG，供 README 用 <picture> 按主题切换。

文字用系统字体栈，不引外部字体：GitHub 走 camo 代理渲染 SVG，外链字体会被丢弃。
"""

from pathlib import Path

W, H = 1200, 300

THEMES = {
    "dark": dict(
        bg=("#0a0e14", "#141c27"),
        grid="#ffffff",
        grid_op=0.045,
        glow="#58a6ff",
        glow_op=0.20,
        title="#f2f6fb",
        tagline="#93a1b1",
        meta="#5f6d7d",
        rule="#1f2a37",
        bar=("#2b3a4d", "#3d5875", "#4a76a8", "#6aa5e0"),
        accent="#58a6ff",
    ),
    "light": dict(
        bg=("#ffffff", "#eef3f9"),
        grid="#0d1b2a",
        grid_op=0.05,
        glow="#2f81f7",
        glow_op=0.13,
        title="#0d1720",
        tagline="#4a5768",
        meta="#7b8898",
        rule="#dbe3ec",
        bar=("#cddced", "#aec7e3", "#8aabd0", "#5b86b3"),
        accent="#2f81f7",
    ),
}


def banner(t):
    b0, b1 = t["bg"]
    name, tagline, meta = "xiawan", "给 AI agent 造能落地的底座", "Python · TypeScript · Go · Java · Swift · Vue"

    # 头图只留排版：右侧留白，视觉重量交给正文的关系图
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="xiawan — {tagline}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{b0}"/>
      <stop offset="1" stop-color="{b1}"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.78" cy="0.18" r="0.62">
      <stop offset="0" stop-color="{t["glow"]}" stop-opacity="{t["glow_op"]}"/>
      <stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M48 0H0V48" fill="none" stroke="{t["grid"]}" stroke-opacity="{t["grid_op"]}"/>
    </pattern>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>

  <rect x="0" y="0" width="{W}" height="3" fill="{t["accent"]}" opacity="0.85"/>
  <rect x="64" y="88" width="3" height="112" rx="1.5" fill="{t["accent"]}" opacity="0.9"/>

  <text x="92" y="132" font-family="SF Pro Display, -apple-system, Segoe UI, Helvetica Neue, Arial, sans-serif"
        font-size="58" font-weight="700" letter-spacing="-1.5" fill="{t["title"]}">{name}</text>

  <text x="92" y="180" font-family="PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans SC, sans-serif"
        font-size="25" font-weight="500" letter-spacing="0.5" fill="{t["tagline"]}">{tagline}</text>

  <text x="92" y="218" font-family="SF Mono, Menlo, Consolas, monospace"
        font-size="13" letter-spacing="1.6" fill="{t["meta"]}">{meta}</text>


  <text x="1112" y="76" text-anchor="end" font-family="SF Mono, Menlo, Consolas, monospace"
        font-size="12" letter-spacing="3" fill="{t["meta"]}" opacity="0.75">GITHUB.COM/JIANXINLIU</text>
</svg>
'''


if __name__ == "__main__":
    out = Path(__file__).parent
    for name, theme in THEMES.items():
        (out / f"header-{name}.svg").write_text(banner(theme), encoding="utf-8")
        print("wrote", out / f"header-{name}.svg")
