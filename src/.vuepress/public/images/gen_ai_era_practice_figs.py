#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「AI 拿走了练习之后」系列配图。

输出：
  src/.vuepress/public/images/ai-era-what-remains.png      —— 外化的 vs 留下来的 + 责任范围公式
  src/.vuepress/public/images/ai-era-wide-fast-deep-long.png —— 宽和快 vs 深和久 + 人该投的四个位置
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib import font_manager

for cand in ["Noto Sans CJK SC", "WenQuanYi Zen Hei", "Noto Sans CJK JP", "DejaVu Sans"]:
    try:
        font_manager.findfont(cand, fallback_to_default=False)
        plt.rcParams["font.sans-serif"] = [cand]
        break
    except Exception:
        continue
plt.rcParams["axes.unicode_minus"] = False

INK, MUTED, LINE, BG = "#1f2933", "#6b7785", "#d4dae1", "#ffffff"
BLUE, GREEN, AMBER, PURPLE, RED, TEAL = "#2f6fb3", "#2e8b6f", "#c8871b", "#6b5ba8", "#c0473c", "#1f7a8c"

OUT = "/workspace/blog/src/.vuepress/public/images/"


def canvas(title, subtitle):
    W, H = 136.0, 76.0
    fig, ax = plt.subplots(figsize=(13.6, 7.6), dpi=170)
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    fig.subplots_adjust(left=0.004, right=0.996, top=0.996, bottom=0.004)
    ax.text(5, 70.4, title, ha="left", va="center", fontsize=22, color=INK, fontweight="bold")
    ax.text(5, 65.2, subtitle, ha="left", va="center", fontsize=11.4, color=MUTED)
    ax.plot([5, 131.5], [61.6, 61.6], color=LINE, linewidth=1.1)
    return fig, ax


def header_bar(ax, x, y, w, h, text, color, fs=11.4):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0,rounding_size=1.4",
                 linewidth=0, facecolor=color))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color="white", fontweight="bold")


# ══════════════════════════════════════════════════════
# 图 1：外化的 vs 留下来的 + 责任范围公式
# ══════════════════════════════════════════════════════
fig, ax = canvas(
    "AI 拿走了什么，人剩下什么",
    "被外化出去的能力在变便宜，没被外化的那几样正在变稀缺",
)

ax.text(5, 58.4, "两条线同时在跑", ha="left", va="center",
        fontsize=11.6, color=INK, fontweight="bold")

header_bar(ax, 5, 51.0, 61, 6.0, "外化出去的 —— 变便宜了", MUTED)
header_bar(ax, 70, 51.0, 61, 6.0, "留下来的 —— 变稀缺了", RED)

LEFT = [
    ("记忆", "2000 年前 · 书写与印刷，把记忆放到体外", BLUE),
    ("生成", "2026 · 大模型，产出接近免费", TEAL),
    ("推理", "2026 · 大模型，推理变成吞吐", PURPLE),
]
RIGHT = [
    ("判断", "分辨哪个方案成立、哪个你愿意承担", AMBER),
    ("注意力", "唯一不能外包的资源", GREEN),
    ("磨练", "在具体的事上，不在读书里", RED),
]

for i, (name, desc, c) in enumerate(LEFT):
    top = 48.8 - i * 8.4
    ax.add_patch(FancyBboxPatch((5, top - 7.2), 61, 7.2,
                 boxstyle="round,pad=0,rounding_size=1.4",
                 linewidth=1.6, edgecolor=c, facecolor=c + "08"))
    ax.add_patch(FancyBboxPatch((5, top - 7.2), 0.9, 7.2,
                 boxstyle="round,pad=0,rounding_size=0.4",
                 linewidth=0, facecolor=c))
    ax.text(8.0, top - 2.3, name, ha="left", va="center",
            fontsize=11.0, color=c, fontweight="bold")
    ax.text(20.0, top - 2.3, desc, ha="left", va="center",
            fontsize=8.8, color=INK)

for i, (name, desc, c) in enumerate(RIGHT):
    top = 48.8 - i * 8.4
    ax.add_patch(FancyBboxPatch((70, top - 7.2), 61, 7.2,
                 boxstyle="round,pad=0,rounding_size=1.4",
                 linewidth=1.6, edgecolor=c, facecolor=c + "08"))
    ax.add_patch(FancyBboxPatch((70, top - 7.2), 0.9, 7.2,
                 boxstyle="round,pad=0,rounding_size=0.4",
                 linewidth=0, facecolor=c))
    ax.text(73.0, top - 2.3, name, ha="left", va="center",
            fontsize=11.0, color=c, fontweight="bold")
    ax.text(85.0, top - 2.3, desc, ha="left", va="center",
            fontsize=8.8, color=INK)

# 责任范围公式
ax.add_patch(FancyBboxPatch((5, 12.6), 126.5, 9.6,
             boxstyle="round,pad=0,rounding_size=1.6",
             linewidth=2.0, edgecolor=BLUE, facecolor=BLUE + "08"))
ax.text(68.25, 19.4, "一个人能负责的范围  ＝  他理解的范围  ＋  他能可靠验证的范围",
        ha="center", va="center", fontsize=14.0, color=BLUE, fontweight="bold")
ax.text(68.25, 14.8, "这个范围不会因为 AI 变强而自动扩大 —— 它取决于你今年理解了多少、验证能力提高了多少",
        ha="center", va="center", fontsize=9.6, color=INK)

# 底部结论
ax.add_patch(FancyBboxPatch((5, 2.5), 126.5, 6.4,
             boxstyle="round,pad=0,rounding_size=1.4",
             linewidth=1.6, edgecolor=RED, facecolor=RED + "0A"))
ax.text(7.0, 5.7, "AI 拿走了练习，所以练习变成了稀缺品 —— 而功夫只在事上长",
        ha="left", va="center", fontsize=10.6, color=RED, fontweight="bold")

fig.savefig(OUT + "ai-era-what-remains.png", dpi=170, facecolor=BG)
print("→ ai-era-what-remains.png")
plt.close(fig)


# ══════════════════════════════════════════════════════
# 图 2：宽和快 vs 深和久 + 人该投的四个位置
# ══════════════════════════════════════════════════════
fig, ax = canvas(
    "AI 负责宽和快，人负责深和久",
    "别跟 AI 比带宽 —— 该投的是会复利、且 AI 通用先验覆盖不到的地方",
)

header_bar(ax, 5, 42.0, 61, 6.0, "AI 负责 · 宽和快", TEAL)
header_bar(ax, 70, 42.0, 61, 6.0, "人负责 · 深和久", AMBER)

# 左栏
ax.add_patch(FancyBboxPatch((5, 18.35), 61, 23.65,
             boxstyle="round,pad=0,rounding_size=1.6",
             linewidth=1.6, edgecolor=TEAL, facecolor=TEAL + "06"))
AI_ROWS = [
    ("先验", "覆盖大部分公开代码与公开知识"),
    ("带宽", "几分钟读完一个代码库"),
    ("产出", "一个人完成过去一个小团队的事"),
    ("短板", "只见过文本，错误不产生后果"),
]
for i, (k, v) in enumerate(AI_ROWS):
    y = 37.6 - i * 4.9
    ax.text(8.0, y, k, ha="left", va="center", fontsize=10.2, color=TEAL, fontweight="bold")
    ax.text(19.0, y, v, ha="left", va="center", fontsize=9.0, color=INK)

# 右栏：四个该投的位置
PLACES = [
    ("少数领域的深层因果模型", "你的行业、你的系统、只有你踩过的坑", GREEN),
    ("判断力和品味", "哪个方案更好、为什么这个不将就", AMBER),
    ("项目与组织的情境知识", "谁在意什么、哪句话是客气话", PURPLE),
    ("定义问题的能力", "这件事到底要解决什么", RED),
]
for i, (t, d, c) in enumerate(PLACES):
    top = 41.2 - i * 5.75
    ax.add_patch(FancyBboxPatch((70, top - 5.5), 61, 5.5,
                 boxstyle="round,pad=0,rounding_size=1.4",
                 linewidth=1.6, edgecolor=c, facecolor=c + "08"))
    ax.add_patch(FancyBboxPatch((70, top - 5.5), 0.9, 5.5,
                 boxstyle="round,pad=0,rounding_size=0.4",
                 linewidth=0, facecolor=c))
    ax.text(73.0, top - 1.9, t, ha="left", va="center",
            fontsize=10.0, color=c, fontweight="bold")
    ax.text(73.0, top - 4.1, d, ha="left", va="center",
            fontsize=8.4, color=MUTED)

# 底部两条
ax.add_patch(FancyBboxPatch((5, 10.4), 126.5, 6.4,
             boxstyle="round,pad=0,rounding_size=1.4",
             linewidth=1.6, edgecolor=BLUE, facecolor=BLUE + "08"))
ax.text(7.0, 13.6, "注意力是唯一不能外包的资源 —— 书替你记住，不替你理解；AI 替你生成，不替你成长",
        ha="left", va="center", fontsize=10.2, color=BLUE, fontweight="bold")

ax.add_patch(FancyBboxPatch((5, 2.4), 126.5, 6.4,
             boxstyle="round,pad=0,rounding_size=1.4",
             linewidth=1.6, edgecolor=RED, facecolor=RED + "0A"))
ax.text(7.0, 5.6, "带宽可以租，能力只能长 —— 在执行和「how」的层面卷，永远卷不过 AI",
        ha="left", va="center", fontsize=10.2, color=RED, fontweight="bold")

fig.savefig(OUT + "ai-era-wide-fast-deep-long.png", dpi=170, facecolor=BG)
print("→ ai-era-wide-fast-deep-long.png")
plt.close(fig)
