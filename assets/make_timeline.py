#!/usr/bin/env python3
"""生成主页用的「近三年节奏 + 主线」SVG，深色 / 浅色两版。

数据：按月的提交数（GitHub API 统计，按作者去重），阶段划分与正文表格一致。
只用系统字体栈，不引外部字体——GitHub 通过 camo 代理渲染 SVG，外链字体会被丢弃。
"""

from pathlib import Path

W, H = 1200, 400
PAD_L, PAD_R = 44, 44
PLOT_W = W - PAD_L - PAD_R
BASE_Y = 268          # 柱状图基线
BAR_MAX = 176         # 最高柱
BAR_W = 18

MONTHS = [
    ("2023-12", 85), ("2024-01", 48), ("2024-02", 81), ("2024-03", 67),
    ("2024-04", 71), ("2024-05", 109), ("2024-06", 70), ("2024-07", 104),
    ("2024-08", 108), ("2024-09", 73), ("2024-10", 108), ("2024-11", 105),
    ("2024-12", 12), ("2025-01", 4), ("2025-02", 2), ("2025-03", 15),
    ("2025-04", 32), ("2025-05", 22), ("2025-06", 35), ("2025-07", 72),
    ("2025-08", 42), ("2025-09", 30), ("2025-10", 41), ("2025-11", 52),
    ("2025-12", 65), ("2026-01", 34), ("2026-02", 19), ("2026-03", 34),
    ("2026-04", 58), ("2026-05", 78), ("2026-06", 322), ("2026-07", 455),
    ("2026-08", 654), ("2026-09", 510), ("2026-10", 341), ("2026-11", 481),
    ("2026-12", 3),
]

# (起始月, 结束月, 标签)
PHASES = [
    ("2023-12", "2024-03", "代理线路平台"),
    ("2024-04", "2024-09", "广告 SDK"),
    ("2024-10", "2024-11", "分账报表"),
    ("2024-12", "2025-05", "节奏放缓"),
    ("2025-06", "2026-03", "投放与平台化"),
    ("2026-04", "2026-08", "内容站与自动化"),
    ("2026-09", "2026-12", "agent 基础设施"),
]

THEMES = {
    "dark": dict(
        bg=("#0a0e14", "#141c27"), grid="#ffffff", grid_op=0.05,
        title="#f2f6fb", tagline="#93a1b1", meta="#5f6d7d",
        bar=("#2f5d8a", "#4a86c4", "#6aa5e0"), band_op=0.9, label="#c3cfdd",
        phase=("#58a6ff", "#7ee787", "#d29922", "#8b949e", "#a371f7", "#39c5cf", "#f778ba"),
    ),
    "light": dict(
        bg=("#ffffff", "#eef3f9"), grid="#0d1b2a", grid_op=0.05,
        title="#0d1720", tagline="#4a5768", meta="#7b8898",
        bar=("#a9c4de", "#7ea8d0", "#5b86b3"), band_op=0.85, label="#33414f",
        phase=("#2f81f7", "#2da44e", "#bf8700", "#6e7781", "#8250df", "#1b7c83", "#bf3989"),
    ),
}

M_INDEX = {m: i for i, (m, _) in enumerate(MONTHS)}


def x_of(i: float) -> float:
    return PAD_L + (i + 0.5) / len(MONTHS) * PLOT_W


def band(i0: int, i1: int) -> tuple[float, float]:
    x0 = PAD_L + i0 / len(MONTHS) * PLOT_W
    x1 = PAD_L + (i1 + 1) / len(MONTHS) * PLOT_W
    return x0, x1


def svg(t, theme_name):
    mx = max(c for _, c in MONTHS)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="2023.12 至 2026.12 的提交节奏与主线阶段">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t["bg"][0]}"/><stop offset="1" stop-color="{t["bg"][1]}"/>
    </linearGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{t["grid"]}" stroke-opacity="{t["grid_op"]}"/>
    </pattern>
    <linearGradient id="bar" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0" stop-color="{t["bar"][0]}"/><stop offset="0.6" stop-color="{t["bar"][1]}"/><stop offset="1" stop-color="{t["bar"][2]}"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <text x="{PAD_L}" y="46" fill="{t["title"]}" font-size="19" font-weight="600" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans SC',sans-serif">近三年：提交节奏与主线</text>
  <text x="{PAD_L}" y="70" fill="{t["tagline"]}" font-size="12.5" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans SC',sans-serif">2023.12 — 2026.12 · 4k+ 次提交 · 80+ 个仓库，多数在企业侧</text>
  <text x="{W-PAD_R}" y="46" fill="{t["meta"]}" font-size="11.5" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">四年 4k+</text>
''']

    # 基线
    parts.append(f'  <line x1="{PAD_L}" y1="{BASE_Y}" x2="{W-PAD_R}" y2="{BASE_Y}" stroke="{t["grid"]}" stroke-opacity="0.18"/>\n')

    # 年份分隔与标签
    for m, _ in MONTHS:
        if m.endswith("-01"):
            x = PAD_L + M_INDEX[m] / len(MONTHS) * PLOT_W
            parts.append(f'  <line x1="{x:.1f}" y1="96" x2="{x:.1f}" y2="{BASE_Y}" stroke="{t["grid"]}" stroke-opacity="0.10" stroke-dasharray="2 4"/>\n')
            parts.append(f'  <text x="{x+4:.1f}" y="92" fill="{t["meta"]}" font-size="10.5" font-family="ui-monospace,Menlo,monospace">{m[:4]}</text>\n')

    # 柱
    for i, (m, c) in enumerate(MONTHS):
        h = max(2.0, c / mx * BAR_MAX)
        x = x_of(i) - BAR_W / 2
        y = BASE_Y - h
        op = 0.35 if c < 20 else (0.6 if c < 80 else 1)
        parts.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{BAR_W}" height="{h:.1f}" rx="2.5" fill="url(#bar)" opacity="{op}">'
                     f'<title>{m}: {c} 次提交</title></rect>\n')

    # 阶段带 + 标签
    for pi, (m0, m1, label) in enumerate(PHASES):
        i0, i1 = M_INDEX[m0], M_INDEX[m1]
        x0, x1 = band(i0, i1)
        col = t["phase"][pi]
        parts.append(f'  <rect x="{x0:.1f}" y="{BASE_Y+14}" width="{x1-x0-3:.1f}" height="6" rx="3" fill="{col}" opacity="{t["band_op"]}"/>\n')
        # 端点标记
        parts.append(f'  <circle cx="{x0:.1f}" cy="{BASE_Y+17}" r="2.6" fill="{col}"/>\n')
        row_y = BASE_Y + 42 if pi % 2 == 0 else BASE_Y + 68
        cx = (x0 + x1) / 2 - 1
        anchor = "middle"
        parts.append(f'  <text x="{cx:.1f}" y="{row_y}" fill="{t["label"]}" font-size="12" text-anchor="{anchor}" '
                     f'font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',\'Noto Sans SC\',sans-serif">{label}</text>\n')
        parts.append(f'  <text x="{cx:.1f}" y="{row_y+14}" fill="{t["meta"]}" font-size="9.5" text-anchor="{anchor}" '
                     f'font-family="ui-monospace,Menlo,monospace">{m0} → {m1}</text>\n')

    parts.append('</svg>\n')
    return "".join(parts)


def main() -> None:
    out = Path(__file__).parent
    for name, theme in THEMES.items():
        p = out / f"timeline-{name}.svg"
        p.write_text(svg(theme, name), encoding="utf-8")
        print(f"wrote {p} ({p.stat().st_size/1024:.1f} KB)")


if __name__ == "__main__":
    main()
