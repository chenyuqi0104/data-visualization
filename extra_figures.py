"""
额外科研图表 — 3D曲面、雷达图、向量场、玫瑰曲线、瀑布图、环形图
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib.gridspec import GridSpec
from matplotlib.patches import FancyBboxPatch, Wedge, FancyArrowPatch
import numpy as np

mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams.update({
    'figure.dpi': 200, 'savefig.dpi': 400, 'savefig.bbox': 'tight', 'font.size': 9,
})

BASE = 'C:/Users/24186/Desktop/数据可视化'

# ==========================================
# Figure 1: 3D 曲面 + 等高线投影
# ==========================================
fig1 = plt.figure(figsize=(10, 7))
ax3d = fig1.add_subplot(111, projection='3d')

X = np.linspace(-3, 3, 100)
Y = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(X, Y)
Z = (1 - X/2 + X**5 + Y**3) * np.exp(-X**2 - Y**2)

surf = ax3d.plot_surface(X, Y, Z, cmap='Spectral', alpha=0.85,
                          linewidth=0, antialiased=True, zorder=1)

# 等高线投影到 z 底面
ax3d.contour(X, Y, Z, zdir='z', offset=Z.min() - 0.3, cmap='Spectral', alpha=0.5, linewidths=0.6)

ax3d.set_xlabel('X 轴', fontsize=9, labelpad=8)
ax3d.set_ylabel('Y 轴', fontsize=9, labelpad=8)
ax3d.set_zlabel('Z 值', fontsize=9, labelpad=8)
ax3d.set_title('3D 势能曲面与等高线投影', fontsize=12, weight='bold', pad=15)

cbar = fig1.colorbar(surf, ax=ax3d, shrink=0.6, pad=0.1)
cbar.set_label('Z 值', fontsize=8)

fig1.savefig(f'{BASE}/fig_3d_surface.png', bbox_inches='tight')
fig1.savefig(f'{BASE}/fig_3d_surface.pdf', bbox_inches='tight')
plt.close(fig1)
print('[OK] fig_3d_surface')

# ==========================================
# Figure 2: 雷达图
# ==========================================
categories = ['精度', '召回率', 'F1 分数', '推理速度', '内存占用', '鲁棒性', '可解释性', '泛化能力']
N = len(categories)
angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
angles += angles[:1]

values = {
    '模型 A': [0.92, 0.88, 0.90, 0.75, 0.60, 0.85, 0.70, 0.80],
    '模型 B': [0.85, 0.91, 0.88, 0.82, 0.72, 0.78, 0.65, 0.75],
    '模型 C': [0.88, 0.85, 0.86, 0.90, 0.85, 0.70, 0.55, 0.82],
}
for k, v in values.items():
    values[k] = v + v[:1]

fig2, ax2 = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))

colors_radar = ['#E41A1C', '#377EB8', '#4DAF4A']
for (name, vals), c in zip(values.items(), colors_radar):
    ax2.fill(angles, vals, alpha=0.12, color=c)
    ax2.plot(angles, vals, 'o-', linewidth=1.8, markersize=5, color=c, label=name)

ax2.set_xticks(angles[:-1])
ax2.set_xticklabels(categories, fontsize=9)
ax2.set_ylim(0, 1)
ax2.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
ax2.set_yticklabels(['0.2', '0.4', '0.6', '0.8', '1.0'], fontsize=7)
ax2.set_title('多模型性能对比雷达图', fontsize=12, weight='bold', pad=18)
ax2.legend(loc='upper right', bbox_to_anchor=(1.25, 1.1), fontsize=8)
ax2.grid(True, linestyle='--', alpha=0.5)

fig2.savefig(f'{BASE}/fig_radar.png', bbox_inches='tight')
fig2.savefig(f'{BASE}/fig_radar.pdf', bbox_inches='tight')
plt.close(fig2)
print('[OK] fig_radar')

# ==========================================
# Figure 3: 向量场 (流线图)
# ==========================================
fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(12, 5))

# 电场向量场
x3 = np.linspace(-2, 2, 16)
y3 = np.linspace(-2, 2, 16)
X3, Y3 = np.meshgrid(x3, y3)
r = np.sqrt(X3**2 + Y3**2) + 0.1
U = X3 / r**2
V = Y3 / r**2
mag = np.sqrt(U**2 + V**2)
U, V = U / mag, V / mag

ax3a.quiver(X3, Y3, U, V, mag, cmap='plasma', scale=20, width=0.004)
ax3a.set_xlim(-2.5, 2.5)
ax3a.set_ylim(-2.5, 2.5)
ax3a.set_xlabel('X')
ax3a.set_ylabel('Y')
ax3a.set_title('(a) 点电荷电场向量场', fontsize=10, weight='bold')
ax3a.set_aspect('equal')
ax3a.grid(True, linestyle='--', alpha=0.3)

# 流线图
y_s = np.linspace(-2, 2, 40)
x_s = np.linspace(-2, 2, 40)
X_s, Y_s = np.meshgrid(x_s, y_s)
U_s = -Y_s
V_s = X_s

ax3b.streamplot(X_s, Y_s, U_s, V_s, color=np.sqrt(U_s**2 + V_s**2),
                cmap='viridis', density=1.2, linewidth=0.8, arrowsize=0.8)
ax3b.set_xlabel('X')
ax3b.set_ylabel('Y')
ax3b.set_title('(b) 旋转流场流线图', fontsize=10, weight='bold')
ax3b.set_aspect('equal')
ax3b.grid(True, linestyle='--', alpha=0.3)

fig3.tight_layout()
fig3.savefig(f'{BASE}/fig_vector_field.png', bbox_inches='tight')
fig3.savefig(f'{BASE}/fig_vector_field.pdf', bbox_inches='tight')
plt.close(fig3)
print('[OK] fig_vector_field')

# ==========================================
# Figure 4: 玫瑰曲线 + 参数方程
# ==========================================
fig4, axes4 = plt.subplots(2, 3, figsize=(12, 8), subplot_kw=dict(polar=True))
axes4 = axes4.flatten()

# 4 瓣玫瑰
theta = np.linspace(0, 2*np.pi, 600)
r4 = np.sin(2 * theta)
axes4[0].fill(theta, r4, alpha=0.4, color='#E41A1C')
axes4[0].plot(theta, r4, color='#E41A1C', linewidth=1.2)
axes4[0].set_title('r = sin(2θ)  4瓣', fontsize=8, pad=8)
axes4[0].set_yticklabels([])

# 5 瓣玫瑰
r5 = np.sin(2.5 * theta)
axes4[1].fill(theta, r5, alpha=0.4, color='#377EB8')
axes4[1].plot(theta, r5, color='#377EB8', linewidth=1.2)
axes4[1].set_title('r = sin(2.5θ)  5瓣', fontsize=8, pad=8)
axes4[1].set_yticklabels([])

# 8 瓣玫瑰
r8 = np.sin(4 * theta)
axes4[2].fill(theta, r8, alpha=0.4, color='#4DAF4A')
axes4[2].plot(theta, r8, color='#4DAF4A', linewidth=1.2)
axes4[2].set_title('r = sin(4θ)  8瓣', fontsize=8, pad=8)
axes4[2].set_yticklabels([])

# 蝴蝶曲线
t_b = np.linspace(0, 12*np.pi, 2000)
r_b = np.exp(np.sin(t_b)) - 2*np.cos(4*t_b) + np.sin((2*t_b - np.pi)/24)**5
axes4[3].plot(t_b, r_b, color='#984EA3', linewidth=0.6)
axes4[3].set_title('蝴蝶曲线', fontsize=8, pad=8)
axes4[3].set_yticklabels([])

# 心形线
t_h = np.linspace(0, 2*np.pi, 500)
r_h = 1 - np.sin(t_h)
axes4[4].fill(t_h, r_h, alpha=0.4, color='#FF7F00')
axes4[4].plot(t_h, r_h, color='#FF7F00', linewidth=1.2)
axes4[4].set_title('r = 1 - sin(θ)  心形线', fontsize=8, pad=8)
axes4[4].set_yticklabels([])

# 阿基米德螺旋
t_s = np.linspace(0, 6*np.pi, 1000)
r_s = t_s / (2*np.pi)
axes4[5].plot(t_s, r_s, color='#A65628', linewidth=0.8)
axes4[5].set_title('阿基米德螺旋', fontsize=8, pad=8)
axes4[5].set_yticklabels([])

fig4.suptitle('极坐标参数方程曲线', fontsize=13, weight='bold', y=1.02)
fig4.tight_layout()
fig4.savefig(f'{BASE}/fig_polar_curves.png', bbox_inches='tight')
fig4.savefig(f'{BASE}/fig_polar_curves.pdf', bbox_inches='tight')
plt.close(fig4)
print('[OK] fig_polar_curves')

# ==========================================
# Figure 5: 瀑布图 (增量分解)
# ==========================================
fig5, ax5 = plt.subplots(figsize=(9, 5.5))

steps = ['初始值', '+ 有机增长', '+ 并购贡献', '- 汇率影响', '- 减值损失',
         '+ 一次性收益', '= 终值']
values = [100, 35, 18, -12, -8, 5, 138]
colors_wf = ['#888888', '#4DAF4A', '#4DAF4A', '#E41A1C', '#E41A1C', '#4DAF4A', '#377EB8']
cumulative = [100, 135, 153, 141, 133, 138, 138]
bottoms = [0, 100, 135, 153, 141, 133, 0]

for i in range(len(steps) - 1):
    ax5.bar(i, values[i], bottom=bottoms[i], color=colors_wf[i],
            edgecolor='white', linewidth=0.8, width=0.55)

    # 连接线
    if i < len(steps) - 2:
        ax5.plot([i + 0.275, i + 1 - 0.275], [cumulative[i], cumulative[i]],
                 'k--', linewidth=0.7, alpha=0.5)

    # 数值标注
    mid = bottoms[i] + values[i] / 2
    sign = '+' if values[i] > 0 else ''
    ax5.text(i, cumulative[i] + 1.5, f'{sign}{values[i]}',
             ha='center', fontsize=8.5, weight='bold', color=colors_wf[i])

# 终值柱
ax5.bar(6, values[-1], color=colors_wf[-1], edgecolor='white', linewidth=0.8, width=0.55)
ax5.text(6, values[-1] + 1.5, f'{values[-1]}', ha='center', fontsize=9, weight='bold', color=colors_wf[-1])

ax5.set_xticks(range(len(steps)))
ax5.set_xticklabels(steps, fontsize=8.5)
ax5.set_ylabel('数值', fontsize=10)
ax5.set_title('瀑布图 — 数值增量分解', fontsize=12, weight='bold', pad=10)
ax5.grid(axis='y', linestyle='--', alpha=0.3)
ax5.set_xlim(-0.5, 6.5)

fig5.tight_layout()
fig5.savefig(f'{BASE}/fig_waterfall.png', bbox_inches='tight')
fig5.savefig(f'{BASE}/fig_waterfall.pdf', bbox_inches='tight')
plt.close(fig5)
print('[OK] fig_waterfall')

# ==========================================
# Figure 6: 嵌套环形图 + 桑基型占比
# ==========================================
fig6, (ax6a, ax6b) = plt.subplots(1, 2, figsize=(12, 5.5))

# 左：环形图
outer_sizes = [35, 25, 20, 12, 8]
outer_labels = ['信息技术', '生物医药', '新能源', '新材料', '其他']
outer_colors = ['#377EB8', '#E41A1C', '#4DAF4A', '#984EA3', '#FF7F00']
inner_sizes = [18, 17, 10, 15, 8, 12, 8, 7, 5]
inner_labels = ['AI', '云服务', '基因编辑', '疫苗', '光伏',
                '锂电池', '碳纤维', '纳米材料', '其他']
inner_colors = ['#6BAED6', '#9ECAE1', '#FB6A4A', '#FC9272',
                '#74C476', '#A1D99B', '#9E9AC8', '#BCBDDC', '#FDAE6B']

ax6a.pie(
    outer_sizes, labels=outer_labels, colors=outer_colors,
    radius=1, wedgeprops=dict(width=0.35, edgecolor='white', linewidth=1.2),
    textprops={'fontsize': 8}, startangle=90, pctdistance=0.82,
    autopct='%1.1f%%'
)
ax6a.pie(
    inner_sizes, labels=inner_labels, colors=inner_colors,
    radius=1 - 0.35, wedgeprops=dict(width=0.35, edgecolor='white', linewidth=0.8),
    textprops={'fontsize': 6.5}, startangle=90, pctdistance=0.55,
    autopct='%1.1f%%'
)
ax6a.set_title('(a) 嵌套环形图', fontsize=10, weight='bold', pad=10)

# 右：水平堆叠条形
categories_bar = ['Q1', 'Q2', 'Q3', 'Q4']
bar_data = {
    '产品 A': [23, 27, 25, 30],
    '产品 B': [18, 20, 22, 19],
    '产品 C': [15, 13, 14, 16],
}
bar_colors = ['#377EB8', '#4DAF4A', '#E41A1C']

y_pos = np.arange(len(categories_bar))
left = np.zeros(len(categories_bar))
for name, vals in bar_data.items():
    ax6b.barh(y_pos, vals, left=left, height=0.5, color=bar_colors.pop(0),
              edgecolor='white', linewidth=0.8, label=name)
    for i, (v, l) in enumerate(zip(vals, left)):
        ax6b.text(l + v/2, i, str(v), ha='center', va='center', fontsize=7.5, color='white', weight='bold')
    left += np.array(vals)

ax6b.set_yticks(y_pos)
ax6b.set_yticklabels(categories_bar, fontsize=9)
ax6b.set_xlabel('销售额（百万元）', fontsize=9)
ax6b.set_title('(b) 水平堆叠柱状图', fontsize=10, weight='bold', pad=10)
ax6b.legend(fontsize=8, loc='lower right')
ax6b.set_xlim(0, 75)
ax6b.grid(axis='x', linestyle='--', alpha=0.3)

fig6.tight_layout()
fig6.savefig(f'{BASE}/fig_donut_stacked.png', bbox_inches='tight')
fig6.savefig(f'{BASE}/fig_donut_stacked.pdf', bbox_inches='tight')
plt.close(fig6)
print('[OK] fig_donut_stacked')

print('\n===== All extra figures generated =====')
