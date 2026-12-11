#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""王阳明心学骨架图：四句教 + 三个核心命题。

输出：src/.vuepress/public/images/wang-yangming-four-sentences.png
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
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

W, H = 136.0, 76.0
fig, ax = plt.subplots(figsize=(13.6, 7.6), dpi=170)
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
fig.subplots_adjust(left=0.004, right=0.996, top=0.996, bottom=0.004)

ax.text(5, 70.4, "王阳明心学的骨架：四句教", ha="left", va="center",
        fontsize=22, color=INK, fontweight="bold")
ax.text(5, 65.2, "良知的角色是判断，不是执行 —— 从心体到格物，是一条完整链路",
        ha="left", va="center", fontsize=11.4, color=MUTED)
ax.plot([5, 131.5], [61.6, 61.6], color=LINE, linewidth=1.1)

# ═══════════ 四句教 ═══════════
ax.text(5, 58.2, "四句教 —— 晚年致良知思想的浓缩（绍兴讲学）",
        ha="left", va="center", fontsize=11.6, color=INK, fontweight="bold")

FOUR = [
    (5.0,   "无善无恶", "心之体", "本体是中、是正，本身不分善恶", BLUE),
    (37.2,  "有善有恶", "意之动", "一念发动，善恶就分出来了", TEAL),
    (69.4,  "知善知恶", "是良知", "良知的职能是判断，不是执行", AMBER),
    (101.6, "为善去恶", "是格物", "照良知去做 —— 阳明重新定义的格物", GREEN),
]
for x, s, t, d, c in FOUR:
    ax.add_patch(FancyBboxPatch((x, 40.0), 30.0, 16.0,
                 boxstyle="round,pad=0,rounding_size=1.6",
                 linewidth=1.8, edgecolor=c, facecolor=c + "08"))
    ax.add_patch(FancyBboxPatch((x, 49.0), 30.0, 7.0,
                 boxstyle="round,pad=0,rounding_size=1.6",
                 linewidth=0, facecolor=c))
    ax.text(x + 15, 52.5, s, ha="center", va="center",
            fontsize=13.4, color="white", fontweight="bold")
    ax.text(x + 2.4, 45.8, t, ha="left", va="center",
            fontsize=10.4, color=c, fontweight="bold")
    ax.text(x + 2.4, 42.0, d, ha="left", va="center",
            fontsize=8.2, color=INK)

for x1, x2 in [(35.6, 36.6), (67.8, 68.8), (100.0, 101.0)]:
    ax.add_patch(FancyArrowPatch((x1, 48.0), (x2, 48.0),
                 arrowstyle="-|>", mutation_scale=10, linewidth=1.4, color=MUTED))

# ═══════════ 三个核心命题 ═══════════
ax.text(5, 35.2, "三个核心命题", ha="left", va="center",
        fontsize=11.6, color=INK, fontweight="bold")

THREE = [
    (5.0, 40.0, "心即理", "理不在心外",
     "「不成去父上求个孝的理」—— 孝是这心的自然发用，不是外面的规范", BLUE),
    (47.75, 40.0, "知行合一", "知是行之始，行是知之成",
     "破两种人：冥行妄作（只做不想）、揣摸影响（只想不做）", PURPLE),
    (90.5, 40.0, "致良知", "良知是裁判，不是运动员",
     "良知常惺惺，功夫在反身向内 —— 不断向内问、向内看", AMBER),
]
for x, w, t, sub, d, c in THREE:
    ax.add_patch(FancyBboxPatch((x, 11.0), w, 20.0,
                 boxstyle="round,pad=0,rounding_size=1.6",
                 linewidth=1.8, edgecolor=c, facecolor=c + "08"))
    ax.add_patch(FancyBboxPatch((x, 25.0), w, 6.0,
                 boxstyle="round,pad=0,rounding_size=1.6",
                 linewidth=0, facecolor=c))
    ax.text(x + 2.4, 28.0, t, ha="left", va="center",
            fontsize=12.2, color="white", fontweight="bold")
    ax.text(x + 2.4, 22.0, sub, ha="left", va="center",
            fontsize=9.8, color=c, fontweight="bold")
    ax.text(x + 2.4, 16.5, d, ha="left", va="center",
            fontsize=8.4, color=INK, linespacing=1.7)

# ═══════════ 底部 ═══════════
BY, BH = 2.5, 6.2
ax.add_patch(FancyBboxPatch((5, BY), 126.5, BH,
             boxstyle="round,pad=0,rounding_size=1.4",
             linewidth=1.6, edgecolor=RED, facecolor=RED + "0A"))
ax.text(7.0, BY + BH / 2,
        "董平：「心外无物」不是主观唯心主义，是利他主义 —— 把全部身心呈现给所有跟你打交道的人、事、物，无分你我",
        ha="left", va="center", fontsize=9.4, color=RED, fontweight="bold")

fig.savefig("/workspace/blog/src/.vuepress/public/images/wang-yangming-four-sentences.png",
            dpi=170, facecolor=BG)
print("→ wang-yangming-four-sentences.png")
