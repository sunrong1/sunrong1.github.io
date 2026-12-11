#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""格物致知的两种读法：朱熹 vs 阳明 对照图。

输出：src/.vuepress/public/images/wang-yangming-gewu-two-ways.png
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

ax.text(5, 70.4, "格物致知的两种读法：朱熹 vs 阳明", ha="left", va="center",
        fontsize=22, color=INK, fontweight="bold")
ax.text(5, 65.2, "同一个词，两个完全相反的功夫方向 —— 阳明说朱子的路「茫茫荡荡，都无着落处」",
        ha="left", va="center", fontsize=11.2, color=MUTED)
ax.plot([5, 131.5], [61.6, 61.6], color=LINE, linewidth=1.1)

# ═══════════ 左栏：朱熹 ═══════════
LX, LW = 5.0, 57.0
ax.add_patch(FancyBboxPatch((LX, 17.5), LW, 38.5,
             boxstyle="round,pad=0,rounding_size=1.7",
             linewidth=1.9, edgecolor=AMBER, facecolor=AMBER + "08"))
ax.add_patch(FancyBboxPatch((LX, 48.0), LW, 8.0,
             boxstyle="round,pad=0,rounding_size=1.7",
             linewidth=0, facecolor=AMBER))
ax.text(LX + 2.6, 53.4, "朱熹 · 即物穷理", ha="left", va="center",
        fontsize=12.4, color="white", fontweight="bold")
ax.text(LX + 2.6, 50.0, "格物 = 接触事物 → 研究其中的道理", ha="left", va="center",
        fontsize=8.4, color="white", alpha=0.9)

# 路径链
path_l = ["格物\n接触事物", "穷理\n研究其理", "致知\n获得知识"]
px = LX + 2.6
for i, t in enumerate(path_l):
    ax.add_patch(FancyBboxPatch((px, 42.0), 15.5, 5.4,
                 boxstyle="round,pad=0,rounding_size=0.9",
                 linewidth=1.3, edgecolor=AMBER, facecolor="white"))
    ax.text(px + 7.75, 44.7, t, ha="center", va="center",
            fontsize=7.8, color=AMBER, fontweight="bold")
    if i < 2:
        ax.add_patch(FancyArrowPatch((px + 15.8, 44.7), (px + 17.4, 44.7),
                     arrowstyle="-|>", mutation_scale=9, linewidth=1.2, color=AMBER))
    px += 17.4

ITEMS_L = [
    ("方向", "向外 —— 向客观事物开放自己"),
    ("对象", "事事物物，逐个研究，层层递进"),
    ("成果", "定理、知识点"),
]
yy = 37.5
for k, v in ITEMS_L:
    ax.add_patch(FancyBboxPatch((LX + 2.6, yy - 1.6), 8.2, 3.2,
                 boxstyle="round,pad=0,rounding_size=0.8",
                 linewidth=0, facecolor=AMBER + "22"))
    ax.text(LX + 6.7, yy, k, ha="center", va="center",
            fontsize=8.4, color=AMBER, fontweight="bold")
    ax.text(LX + 12.4, yy, v, ha="left", va="center",
            fontsize=8.4, color=INK)
    yy -= 5.2

ax.text(LX + 2.6, 22.4, "阳明的批驳：", ha="left", va="center",
        fontsize=8.4, color=RED, fontweight="bold")
ax.text(LX + 2.6, 19.8, "「析『心』与『理』而为二矣」", ha="left", va="center",
        fontsize=8.6, color=RED)

# ═══════════ 中间 VS ═══════════
ax.add_patch(FancyBboxPatch((64.5, 33.0), 7.0, 7.0,
             boxstyle="round,pad=0,rounding_size=1.2",
             linewidth=0, facecolor=LINE + "88"))
ax.text(68.0, 36.5, "VS", ha="center", va="center",
        fontsize=11.0, color=INK, fontweight="bold")

# ═══════════ 右栏：阳明 ═══════════
RX, RW = 74.0, 57.5
ax.add_patch(FancyBboxPatch((RX, 17.5), RW, 38.5,
             boxstyle="round,pad=0,rounding_size=1.7",
             linewidth=1.9, edgecolor=GREEN, facecolor=GREEN + "08"))
ax.add_patch(FancyBboxPatch((RX, 48.0), RW, 8.0,
             boxstyle="round,pad=0,rounding_size=1.7",
             linewidth=0, facecolor=GREEN))
ax.text(RX + 2.6, 53.4, "阳明 · 格者正也", ha="left", va="center",
        fontsize=12.4, color="white", fontweight="bold")
ax.text(RX + 2.6, 50.0, "格物 = 把事情做端正（「物」字即是「事」字）", ha="left", va="center",
        fontsize=8.4, color="white", alpha=0.9)

path_r = ["诚意", "正心", "格物\n正事", "致知\n致良知"]
px = RX + 2.6
for i, t in enumerate(path_r):
    w = 11.8
    ax.add_patch(FancyBboxPatch((px, 42.0), w, 5.4,
                 boxstyle="round,pad=0,rounding_size=0.9",
                 linewidth=1.3, edgecolor=GREEN, facecolor="white"))
    ax.text(px + w / 2, 44.7, t, ha="center", va="center",
            fontsize=7.8, color=GREEN, fontweight="bold")
    if i < 3:
        ax.add_patch(FancyArrowPatch((px + w + 0.3, 44.7), (px + w + 1.7, 44.7),
                     arrowstyle="-|>", mutation_scale=9, linewidth=1.2, color=GREEN))
    px += w + 1.9

ITEMS_R = [
    ("方向", "向内 —— 功夫全在身心上做"),
    ("对象", "物的指向是意念，意念离不开心"),
    ("成果", "至善 —— 格物即致知，修德亦是求知"),
]
yy = 37.5
for k, v in ITEMS_R:
    ax.add_patch(FancyBboxPatch((RX + 2.6, yy - 1.6), 8.2, 3.2,
                 boxstyle="round,pad=0,rounding_size=0.8",
                 linewidth=0, facecolor=GREEN + "22"))
    ax.text(RX + 6.7, yy, k, ha="center", va="center",
            fontsize=8.4, color=GREEN, fontweight="bold")
    ax.text(RX + 12.4, yy, v, ha="left", va="center",
            fontsize=8.4, color=INK)
    yy -= 5.2

ax.text(RX + 2.6, 22.4, "阳明的定义：", ha="left", va="center",
        fontsize=8.4, color=GREEN, fontweight="bold")
ax.text(RX + 2.6, 19.8, "「格者，正也，正其不正以归于正也」", ha="left", va="center",
        fontsize=8.6, color=GREEN)

# ═══════════ 底部 ═══════════
BY, BH = 3.0, 13.0
ax.add_patch(FancyBboxPatch((5, BY), 126.5, BH,
             boxstyle="round,pad=0,rounding_size=1.7",
             linewidth=1.9, edgecolor=BLUE, facecolor=BLUE + "06"))
ax.add_patch(FancyBboxPatch((5, BY + BH - 4.4), 126.5, 4.4,
             boxstyle="round,pad=0,rounding_size=1.7",
             linewidth=0, facecolor=BLUE))
ax.text(7.0, BY + BH - 2.2, "两条路的三个共同点", ha="left", va="center",
        fontsize=10.6, color="white", fontweight="bold")

BOTTOM = [
    ("物无所谓正不正", "物是「意的指向」—— 意是头脑里的念头，\n念头当然离不开心。正不正，看你怎么对它", BLUE),
    ("无需层层递进", "良知本身就是正的，不需要先「致知」再「格物」——\n格物即致知，为善去恶无非是诚意的事", AMBER),
    ("两个都叫「敬」字", "朱熹要添个「敬」字才能落到身心上；阳明说\n不必添 —— 诚意已是学问的大头脑处", PURPLE),
]
bx = 7.0
for t, d, c in BOTTOM:
    ax.add_patch(FancyBboxPatch((bx, BY + 1.4), 39.4, 7.0,
                 boxstyle="round,pad=0,rounding_size=1.0",
                 linewidth=1.3, edgecolor=c, facecolor=c + "10"))
    ax.text(bx + 2.0, BY + 6.6, t, ha="left", va="center",
            fontsize=8.8, color=c, fontweight="bold")
    ax.text(bx + 2.0, BY + 3.4, d, ha="left", va="center",
            fontsize=7.2, color=INK, linespacing=1.5)
    bx += 40.8

fig.savefig("/workspace/blog/src/.vuepress/public/images/wang-yangming-gewu-two-ways.png",
            dpi=170, facecolor=BG)
print("→ wang-yangming-gewu-two-ways.png")
