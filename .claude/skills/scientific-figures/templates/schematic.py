"""
示意图模板 — 箭头、标注框、流程图元素、自定义图形
用于绘制实验装置、方法原理、模型架构等示意图
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.patches as mpatches
import numpy as np

mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams.update({
    'figure.dpi': 150, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
    'font.size': 10,
})

# ===== 流程图式示意图 =====
fig, ax = plt.subplots(figsize=(10, 5))
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)
ax.axis('off')

# --- 绘制模块 ---
def draw_box(ax, xy, width, height, text, color='#E3ECF5', edgecolor='#377EB8', fontsize=9):
    """绘制圆角矩形框"""
    rect = mpatches.FancyBboxPatch(xy, width, height,
                                   boxstyle="round,pad=0.3",
                                   facecolor=color, edgecolor=edgecolor, linewidth=1.5)
    ax.add_patch(rect)
    rx, ry = xy
    ax.text(rx + width / 2, ry + height / 2, text, ha='center', va='center',
            fontsize=fontsize, weight='bold')

def draw_arrow(ax, start, end, color='#333333', style='->'):
    """绘制箭头"""
    ax.annotate('', xy=end, xytext=start,
                arrowprops=dict(arrowstyle=style, color=color,
                                lw=1.5, connectionstyle='arc3,rad=0'))

# 输入
draw_box(ax, (0.3, 3.3), 1.8, 1.2, '输入数据\n(CSV / Excel / API)', '#F5E6D3', '#D4A76A', 8)
draw_box(ax, (0.3, 1.2), 1.8, 1.2, '实验参数\n(JSON / YAML)', '#F5E6D3', '#D4A76A', 8)

# 处理
draw_box(ax, (3.5, 3.3), 1.8, 1.2, '数据预处理\n(清洗 / 标准化)', '#D5E8D4', '#4DAF4A', 8)
draw_box(ax, (3.5, 1.2), 1.8, 1.2, '特征工程\n(PCA / 编码)', '#E3D4E8', '#984EA3', 8)

# 核心
draw_box(ax, (6.7, 2.0), 2.0, 2.0, '模型训练\n& 交叉验证', '#FFE6CC', '#FF7F00', 10)

# 输出
draw_box(ax, (10.0, 2.0), 2.0, 2.0, '科研图表\n(PDF / PNG / SVG)', '#D5E8D4', '#4DAF4A', 10)

# --- 绘制箭头 ---
draw_arrow(ax, (2.1, 3.9), (3.5, 3.9))
draw_arrow(ax, (2.1, 1.8), (3.5, 1.8))
draw_arrow(ax, (5.3, 3.6), (6.7, 3.6))
draw_arrow(ax, (5.3, 1.5), (6.7, 2.5))
draw_arrow(ax, (5.3, 3.9), (6.7, 3.3))
draw_arrow(ax, (8.7, 3.0), (10.0, 3.0))

# --- 标注 ---
ax.text(6.0, 4.8, '科研数据处理与可视化流程', ha='center', fontsize=14, weight='bold')
ax.text(6.0, 4.5, '数据处理流水线示意图', ha='center', fontsize=9, style='italic', color='#666666')

fig.savefig('schematic_demo.pdf', bbox_inches='tight')
fig.savefig('schematic_demo.png', bbox_inches='tight')
plt.close()
print('[OK] Generated: schematic_demo.pdf, schematic_demo.png')
