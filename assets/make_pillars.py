#!/usr/bin/env python3
"""生成正文关系图：agent 周围挂着的四块底座。

深/浅两版，README 里用 <picture> 按主题切换。
文字一律走系统字体栈，不引外部字体（GitHub 用 camo 代理 SVG，外链字体会被丢弃）。
"""

from pathlib import Path

W, H = 920, 460
NW, NH = 214, 86

CENTER = (375, 192, 170, 76)  # x, y, w, h

NODES = [
    # 仓库, 标题, 一句话, 颜色, 左上角
    ("Quay", "数据入口", "人机共用的数据库工作台", "#58a6ff", (76, 50)),
    ("wellspring", "凭证与隐私", "用得到密钥，看不到密钥", "#a371f7", (630, 50)),
    ("cc-im-bridge", "触达与审批", "在手机上对话并审批", "#3fb950", (76, 324)),
    ("berth", "上架", "一个镜像就上线", "#d29922", (630, 324)),
]

THEMES = {
    "dark": dict(
        bg=("#0a0e14", "#101823"),
        grid="#ffffff", grid_op=0.04,
        node_fill="#111a24", node_stroke="#233140",
        title="#e8eef6", sub="#7d8b9b",
        center_fill="#16232f", center_stroke="#2b3d50",
    ),
    "light": dict(
        bg=("#ffffff", "#f4f7fb"),
        grid="#0d1b2a", grid_op=0.045,
        node_fill="#ffffff", node_stroke="#dce5ef",
        title="#0d1720", sub="#6b7a8a",
        center_fill="#eef4fb", center_stroke="#c9d8e8",
    ),
}

SANS = "PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans SC, sans-serif"
MONO = "SF Mono, Menlo, Consolas, monospace"
DISPLAY = "SF Pro Display, -apple-system, Segoe UI, Helvetica Neue, Arial, sans-serif"


def diagram(t):
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-label="agent 的四块底座：数据入口、凭证与隐私、触达与审批、上架">',
        "  <defs>",
        '    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">',
        f'      <stop offset="0" stop-color="{t["bg"][0]}"/>',
        f'      <stop offset="1" stop-color="{t["bg"][1]}"/>',
        "    </linearGradient>",
        '    <pattern id="grid" width="46" height="46" patternUnits="userSpaceOnUse">',
        f'      <path d="M46 0H0V46" fill="none" stroke="{t["grid"]}" stroke-opacity="{t["grid_op"]}"/>',
        "    </pattern>",
        "  </defs>",
        f'  <rect width="{W}" height="{H}" fill="url(#bg)"/>',
        f'  <rect width="{W}" height="{H}" fill="url(#grid)"/>',
    ]

    cx, cy, cw, ch = CENTER
    anchors = {
        "Quay": (f"M {cx + 4} {cy + 14} Q 300 168 292 136", 292, 136),
        "wellspring": (f"M {cx + cw - 4} {cy + 14} Q 620 168 628 136", 628, 136),
        "cc-im-bridge": (f"M {cx + 4} {cy + ch - 14} Q 300 292 292 324", 292, 324),
        "berth": (f"M {cx + cw - 4} {cy + ch - 14} Q 620 292 628 324", 628, 324),
    }
    for repo, _title, _desc, color, _pos in NODES:
        d, ex, ey = anchors[repo]
        out.append(
            f'  <path d="{d}" fill="none" stroke="{color}" stroke-opacity="0.45" '
            f'stroke-width="1.5" stroke-dasharray="5 5"/>'
        )
        out.append(
            f'  <circle cx="{ex}" cy="{ey}" r="3.5" fill="{color}" stroke="{t["node_fill"]}" stroke-width="2"/>'
        )

    # 中心：agent
    out += [
        f'  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" '
        f'fill="{t["center_fill"]}" stroke="{t["center_stroke"]}" stroke-width="1.5"/>',
        f'  <text x="{cx + cw / 2}" y="{cy + 33}" text-anchor="middle" font-family="{DISPLAY}" '
        f'font-size="21" font-weight="700" letter-spacing="0.3" fill="{t["title"]}">Agent</text>',
        f'  <text x="{cx + cw / 2}" y="{cy + 54}" text-anchor="middle" font-family="{SANS}" '
        f'font-size="12.5" fill="{t["sub"]}">写代码 · 调工具 · 落库</text>',
    ]

    # 四个节点：仓库名 / 中文标题 / 一句话
    for repo, title, desc, color, (x, y) in NODES:
        out += [
            f'  <rect x="{x}" y="{y}" width="{NW}" height="{NH}" rx="13" '
            f'fill="{t["node_fill"]}" stroke="{t["node_stroke"]}" stroke-width="1.5"/>',
            f'  <rect x="{x}" y="{y + 18}" width="3" height="{NH - 36}" rx="1.5" fill="{color}"/>',
            f'  <text x="{x + 22}" y="{y + 26}" font-family="{MONO}" font-size="10.5" '
            f'letter-spacing="1.2" fill="{color}">{repo.upper()}</text>',
            f'  <text x="{x + 22}" y="{y + 49}" font-family="{SANS}" font-size="16.5" '
            f'font-weight="600" fill="{t["title"]}">{title}</text>',
            f'  <text x="{x + 22}" y="{y + 71}" font-family="{SANS}" font-size="12.5" '
            f'fill="{t["sub"]}">{desc}</text>',
        ]

    out.append("</svg>\n")
    return "\n".join(out)


if __name__ == "__main__":
    here = Path(__file__).parent
    for name, theme in THEMES.items():
        (here / f"pillars-{name}.svg").write_text(diagram(theme), encoding="utf-8")
        print("wrote", here / f"pillars-{name}.svg")
