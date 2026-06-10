"""
科研图表 Skill 海报 — 步骤式排版
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
from matplotlib.patches import Arc, Wedge, Polygon, Rectangle, PathPatch
from matplotlib.path import Path
import numpy as np

mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False

BASE = 'C:/Users/24186/Desktop/数据可视化'

fig, ax = plt.subplots(figsize=(14, 18))
ax.set_xlim(0, 14)
ax.set_ylim(0, 18)
ax.set_aspect('equal')
ax.axis('off')

# ============================
# 配色系统
# ============================
C = {
    'bg':      '#080c1a',
    'card':    '#111633',
    'card2':   '#161c3d',
    'border':  '#1e2a50',
    'blue':    '#5b9bd5',
    'cyan':    '#00c9db',
    'green':   '#51cf66',
    'orange':  '#f77f3e',
    'pink':    '#e84393',
    'yellow':  '#ffe066',
    'purple':  '#9775fa',
    'white':   '#e8eaf0',
    'gray':    '#8b90a8',
    'muted':   '#535878',
    'grid':    '#151d3a',
}

# ============================
# 背景
# ============================
ax.add_patch(Rectangle((0, 0), 14, 18, facecolor=C['bg'], edgecolor='none', zorder=0))

# 顶部大光晕
for i in range(55):
    a = max(0.003, 0.055 - i * 0.0009)
    ax.add_patch(Circle((7, 16.5), 2.8 + i * 0.14,
                 facecolor=C['blue'], edgecolor='none', alpha=a, zorder=1))

# 中右光晕
for i in range(30):
    a = max(0.003, 0.035 - i * 0.001)
    ax.add_patch(Circle((12, 8.5), 1.8 + i * 0.13,
                 facecolor=C['purple'], edgecolor='none', alpha=a, zorder=1))

# 左下光晕
for i in range(25):
    a = max(0.003, 0.03 - i * 0.001)
    ax.add_patch(Circle((2.5, 2), 1.5 + i * 0.12,
                 facecolor=C['cyan'], edgecolor='none', alpha=a, zorder=1))

# 细网格
for x in np.linspace(0.3, 13.7, 28):
    ax.plot([x, x], [0, 18], color=C['grid'], linewidth=0.1, alpha=0.6, zorder=2)
for y in np.linspace(0.3, 17.7, 36):
    ax.plot([0.3, 13.7], [y, y], color=C['grid'], linewidth=0.1, alpha=0.6, zorder=2)

# ============================
# 顶部标题区域
# ============================
# 装饰线
ax.plot([3.5, 10.5], [17.2, 17.2], color=C['blue'], linewidth=2, alpha=0.6, zorder=3)
ax.plot([4.5, 9.5], [17.05, 17.05], color=C['cyan'], linewidth=0.8, alpha=0.35, zorder=3)

ax.text(7, 17.55, '科 研 图 表 绘 制', ha='center', va='center',
        fontsize=38, weight='bold', color=C['white'], zorder=5)

# 标题渐变下划线
steps_colors_line = [C['blue'], C['cyan'], C['green'], C['orange'], C['purple']]
for i in range(5):
    segment_w = 1.0
    start_x = 4.5 + i * 1.0
    ax.plot([start_x, start_x + segment_w], [17.1, 17.1],
            color=steps_colors_line[i], linewidth=3.5, alpha=0.7, zorder=5)

ax.text(7, 16.7, 'Scientific Figures Skill', ha='center', va='center',
        fontsize=15, color=C['gray'], style='italic', zorder=5)
ax.text(7, 16.3, '五步从零到论文图表', ha='center', va='center',
        fontsize=12, color=C['muted'], zorder=5)

# ============================
# 步骤区域 — 5步流程
# ============================
steps = [
    {
        'num': '01', 'title': '环境自检', 'subtitle': '一分钟确认就绪',
        'desc': 'Skill 自动检测 Python / Matplotlib / numpy 等关键依赖，\n中文字体是否可用，确保环境就绪再开始。',
        'color': C['blue'], 'y': 13.5,
    },
    {
        'num': '02', 'title': '描述需求', 'subtitle': '对话式确认',
        'desc': '告诉 Skill 你要什么：图表类型、数据来源、输出格式、\n尺寸比例、配色偏好、期刊要求。信息不全会自动追问。',
        'color': C['cyan'], 'y': 10.5,
    },
    {
        'num': '03', 'title': '生成代码', 'subtitle': '自动编写脚本',
        'desc': 'Skill 匹配最佳模板，编写 Python 脚本。自动处理中文字体、\n高 DPI 输出、矢量 PDF 导出、九段线 / 南海插图等细节。',
        'color': C['green'], 'y': 7.5,
    },
    {
        'num': '04', 'title': '运行导出', 'subtitle': '一键生成双格式',
        'desc': '执行脚本，同时输出 PDF 矢量文件（期刊/LaTeX 投稿）\n和 PNG 位图（PPT/Word/网页），400 DPI 高分辨率。',
        'color': C['orange'], 'y': 4.5,
    },
    {
        'num': '05', 'title': '迭代优化', 'subtitle': '不满意随时改',
        'desc': '换配色、改标注、调尺寸、增删子图、加显著性标注……\n对话中说一句，Skill 秒级重绘，从初稿到终稿一气呵成。',
        'color': C['purple'], 'y': 1.5,
    },
]

for step in steps:
    y = step['y']
    c = step['color']
    # 统一左边界
    step_x = 0.7

    # ---- 编号大圆 ----
    ax.add_patch(Circle((step_x + 0.75, y + 1.4), 0.58, facecolor=c, edgecolor='none', alpha=0.15, zorder=5))
    ax.add_patch(Circle((step_x + 0.75, y + 1.4), 0.58, facecolor='none', edgecolor=c, linewidth=2, alpha=0.6, zorder=6))
    ax.text(step_x + 0.75, y + 1.4, step['num'], ha='center', va='center',
            fontsize=18, weight='bold', color=c, zorder=7)

    # ---- 步骤连接线 ----
    if step['num'] != '05':
        next_y = y - 0.3
        ax.plot([step_x + 0.75, step_x + 0.75], [y + 0.8, next_y + 2.2],
                color=c, linewidth=1.2, alpha=0.25, linestyle='-', zorder=4)

    # ---- 信息卡片 ----
    card_w, card_h = 5.8, 2.35
    rect = FancyBboxPatch((step_x + 1.6, y), card_w, card_h,
                          boxstyle="round,pad=0.2",
                          facecolor=C['card'], edgecolor=C['border'], linewidth=0.8, zorder=5)
    ax.add_patch(rect)

    # 卡片左侧色条
    ax.plot([step_x + 1.8, step_x + 1.8], [y + 0.3, y + card_h - 0.3], color=c, linewidth=3, alpha=0.7, zorder=6)

    # 标题
    ax.text(step_x + 2.2, y + 1.95, step['title'], ha='left', va='center',
            fontsize=16, weight='bold', color=c, zorder=6)
    # 副标题
    ax.text(step_x + 2.2, y + 1.55, step['subtitle'], ha='left', va='center',
            fontsize=9, color=C['muted'], style='italic', zorder=6)

    # 描述
    ax.text(step_x + 2.2, y + 0.85, step['desc'], ha='left', va='center',
            fontsize=9, color=C['white'], linespacing=1.6, zorder=6)

# ============================
# 右侧面板 — 图表类型速览
# ============================
panel_x, panel_y = 7.5, 1.5
panel_w, panel_h = 5.8, 13.5

panel_rect = FancyBboxPatch((panel_x, panel_y), panel_w, panel_h,
                             boxstyle="round,pad=0.25",
                             facecolor=C['card'], edgecolor=C['border'], linewidth=0.8, zorder=5)
ax.add_patch(panel_rect)

ax.text(panel_x + panel_w/2, panel_y + 12.8, '15 种图表类型', ha='center', va='center',
        fontsize=15, weight='bold', color=C['white'], zorder=6)
ax.plot([panel_x + 1.0, panel_x + panel_w - 1.0], [panel_y + 12.45, panel_y + 12.45],
        color=C['blue'], linewidth=1, alpha=0.5, zorder=6)

chart_types = [
    ('1', '折线图',     '多系列 · 误差棒 · 双Y轴',     C['blue']),
    ('2', '散点图',     '分类着色 · 拟合线 · 色彩映射', C['cyan']),
    ('3', '柱状图',     '分组 · 堆叠 · 误差棒',         C['green']),
    ('4', '箱线图',     '小提琴图 · 散点叠加 · 显著性', C['orange']),
    ('5', '热力图',     '相关性矩阵 · 混淆矩阵',        C['pink']),
    ('6', '地图可视化', 'Choropleth · 九段线 · 气泡',  C['yellow']),
    ('7', '3D 曲面',    '曲面渲染 · 等高线投影',        C['purple']),
    ('8', '雷达图',     '多指标对比 · 极坐标',          C['blue']),
    ('9', '向量场',     'Quiver · Streamplot',         C['cyan']),
    ('10','极坐标曲线', '玫瑰曲线 · 心形线 · 螺旋',    C['green']),
    ('11','瀑布图',     '增量分解 · 正负贡献',          C['orange']),
    ('12','环形图',     '嵌套环形 · 堆叠占比',          C['pink']),
    ('13','多子图',     'GridSpec · ABCD标注',          C['yellow']),
    ('14','示意图',     '流程图 · 箭头标注',            C['purple']),
    ('15','统计图',     '直方图 · KDE密度 · Q-Q',      C['blue']),
]

for i, (num, name, desc, color) in enumerate(chart_types):
    cy = panel_y + 11.6 - i * 0.82

    # 编号小圆
    ax.add_patch(Circle((panel_x + 0.7, cy), 0.2, facecolor=color, edgecolor='none', alpha=0.25, zorder=7))
    ax.text(panel_x + 0.7, cy, num, ha='center', va='center',
            fontsize=7, weight='bold', color=color, zorder=8)

    ax.text(panel_x + 1.15, cy, name, ha='left', va='center',
            fontsize=9.5, weight='bold', color=C['white'], zorder=7)
    ax.text(panel_x + 2.9, cy, desc, ha='left', va='center',
            fontsize=7, color=C['gray'], zorder=7)

# ============================
# 页脚
# ============================
ax.text(7, 0.9, 'Claude Code Skill   |   Python + Matplotlib + Geopandas   |   适配 Nature / Science / IEEE / Elsevier',
        ha='center', va='center', fontsize=9, color=C['muted'], zorder=5)
ax.plot([3, 11], [0.5, 0.5], color=C['border'], linewidth=1, zorder=5)

# ============================
# 装饰元素
# ============================

# 左侧折线装饰
lx = np.linspace(0.5, 1.6, 7)
ly = 17.6 + np.array([0.0, 0.18, 0.06, 0.32, 0.14, 0.36, 0.22])
ax.plot(lx, ly, color=C['cyan'], linewidth=1, alpha=0.35, zorder=4)
ax.scatter(lx, ly, s=6, color=C['cyan'], alpha=0.3, zorder=4)

# 右侧散点装饰
rx = np.linspace(12.2, 13.5, 8)
ry = 17.6 + np.array([0.08, 0.3, 0.04, 0.38, 0.15, 0.28, 0.06, 0.35])
ax.scatter(rx, ry, s=14, color=C['orange'], alpha=0.3, zorder=4)

# 柱状装饰
np.random.seed(7)
for i in range(7):
    bx = 11.5 + i * 0.22
    bh = np.random.uniform(0.2, 0.7)
    rect = FancyBboxPatch((bx, 0.7), 0.18, bh,
                          boxstyle="round,pad=0.03",
                          facecolor=C['blue'], edgecolor='none', alpha=0.18, zorder=4)
    ax.add_patch(rect)

# 热力格装饰
np.random.seed(3)
for i in range(5):
    for j in range(5):
        ax.add_patch(FancyBboxPatch(
            (11.5 + j * 0.22, 0.7 + i * 0.22), 0.19, 0.19,
            boxstyle="square,pad=0.02",
            facecolor=C['orange'], edgecolor='none',
            alpha=np.random.uniform(0.08, 0.22), zorder=4))

# 装饰圆环
for i in range(4):
    ax.add_patch(Circle((0.5, 0.5), 0.3 + i*0.15, facecolor='none',
                 edgecolor=C['pink'], linewidth=0.5, alpha=0.18 - i*0.04, zorder=4))
for i in range(4):
    ax.add_patch(Circle((13.5, 17.5), 0.25 + i*0.12, facecolor='none',
                 edgecolor=C['cyan'], linewidth=0.5, alpha=0.15 - i*0.03, zorder=4))

# ============================
# 输出
# ============================
fig.savefig(f'{BASE}/poster.png', dpi=200, bbox_inches='tight',
            facecolor=C['bg'], edgecolor='none')
fig.savefig(f'{BASE}/poster.pdf', dpi=200, bbox_inches='tight',
            facecolor=C['bg'], edgecolor='none')
plt.close()
print('[OK] Generated: poster.png, poster.pdf')
