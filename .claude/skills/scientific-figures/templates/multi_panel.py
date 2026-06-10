"""
多子图组合排版模板 — 不均匀布局、共用坐标轴、ABCD 标注
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np
from matplotlib.gridspec import GridSpec

mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams.update({
    'figure.dpi': 150, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
    'font.size': 10, 'axes.labelsize': 10, 'axes.titlesize': 11,
})

# ===== 数据 =====
x = np.linspace(0, 4 * np.pi, 200)
y1 = np.sin(x)
y2 = np.cos(x)

# 散点数据
np.random.seed(42)
x_scatter = np.random.uniform(0, 10, 60)
y_scatter = 0.7 * x_scatter + np.random.normal(0, 1, 60)

# ===== 复杂布局：GridSpec =====
fig = plt.figure(figsize=(10, 8))
gs = GridSpec(2, 3, figure=fig, hspace=0.35, wspace=0.35,
              height_ratios=[1, 1], width_ratios=[1, 1, 0.6])

# 子图 A：折线图（占据 1 行 2 列）
ax_a = fig.add_subplot(gs[0, :2])
ax_a.plot(x, y1, color='#E41A1C', label='sin(x)')
ax_a.plot(x, y2, color='#377EB8', label='cos(x)')
ax_a.fill_between(x, y1, alpha=0.1, color='#E41A1C')
ax_a.set_xlabel('x')
ax_a.set_ylabel('y')
ax_a.legend(loc='upper right', fontsize=8)
ax_a.grid(True, linestyle='--', alpha=0.4)
ax_a.text(-0.05, 1.05, '(A)', transform=ax_a.transAxes, fontsize=13, fontweight='bold')

# 子图 B：散点图 + 拟合
ax_b = fig.add_subplot(gs[1, 0])
ax_b.scatter(x_scatter, y_scatter, c='#4DAF4A', s=35, edgecolors='white',
             linewidth=0.3, alpha=0.8)
z = np.polyfit(x_scatter, y_scatter, 1)
x_fit = np.linspace(0, 10, 50)
ax_b.plot(x_fit, np.polyval(z, x_fit), 'k--', linewidth=1)
ax_b.set_xlabel('X')
ax_b.set_ylabel('Y')
ax_b.text(-0.1, 1.05, '(B)', transform=ax_b.transAxes, fontsize=13, fontweight='bold')

# 子图 C：直方图
ax_c = fig.add_subplot(gs[1, 1])
data_hist = np.random.normal(0, 1, 300)
ax_c.hist(data_hist, bins=25, color='#984EA3', alpha=0.75, edgecolor='white', linewidth=0.5)
ax_c.axvline(x=0, color='red', linestyle='--', linewidth=1.2, label='均值=0')
ax_c.set_xlabel('值')
ax_c.set_ylabel('频数')
ax_c.legend(fontsize=7)
ax_c.text(-0.1, 1.05, '(C)', transform=ax_c.transAxes, fontsize=13, fontweight='bold')

# 子图 D：箱线图（占据两行）
ax_d = fig.add_subplot(gs[:, 2])
data_box = [np.random.normal(loc, scale, 80) for loc, scale in
            [(0, 1), (1, 1.5), (0.5, 0.8), (2, 1.2)]]
bp = ax_d.boxplot(data_box, patch_artist=True, widths=0.5,
                  labels=['组1', '组2', '组3', '组4'])
colors_box = ['#E41A1C', '#377EB8', '#4DAF4A', '#FF7F00']
for patch, c in zip(bp['boxes'], colors_box):
    patch.set_facecolor(c)
    patch.set_alpha(0.7)
ax_d.set_ylabel('测量值')
ax_d.grid(axis='y', linestyle='--', alpha=0.3)
ax_d.text(-0.25, 1.05, '(D)', transform=ax_d.transAxes, fontsize=13, fontweight='bold')

fig.savefig('multi_panel_demo.pdf', bbox_inches='tight')
fig.savefig('multi_panel_demo.png', bbox_inches='tight')
plt.close()
print('[OK] Generated: multi_panel_demo.pdf, multi_panel_demo.png')
