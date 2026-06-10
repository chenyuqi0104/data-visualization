"""
散点图模板 — 分类着色、拟合线、色彩映射
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams.update({
    'figure.dpi': 150, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
    'font.size': 10, 'axes.labelsize': 11, 'axes.titlesize': 12,
})

# ===== 生成示例数据 =====
np.random.seed(42)
n = 80
x = np.random.uniform(0, 10, n)
y = 0.8 * x + np.random.normal(0, 1.2, n)

# 分类标签（模拟 3 组不同条件）
groups = np.random.choice(['对照组', '处理组 A', '处理组 B'], n)
colors_map = {'对照组': '#377EB8', '处理组 A': '#E41A1C', '处理组 B': '#4DAF4A'}
markers_map = {'对照组': 'o', '处理组 A': 's', '处理组 B': '^'}

# 连续变量用于色彩映射
continuous = np.random.uniform(0, 100, n)

# ===== 双面板：分类着色 + 连续色彩映射 =====
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# 左图：分类着色 + 线性拟合
for grp in colors_map:
    mask = groups == grp
    ax1.scatter(x[mask], y[mask], c=colors_map[grp], marker=markers_map[grp],
                label=grp, s=40, edgecolors='white', linewidth=0.5, alpha=0.85)

# 拟合线
z = np.polyfit(x, y, 1)
x_fit = np.linspace(0, 10, 100)
ax1.plot(x_fit, np.polyval(z, x_fit), 'k--', linewidth=1, alpha=0.6,
         label=f'线性拟合 (R²={np.corrcoef(x,y)[0,1]**2:.2f})')
ax1.set_xlabel('X 变量')
ax1.set_ylabel('Y 变量')
ax1.legend(fontsize=8)
ax1.set_title('分类散点 + 线性拟合')

# 右图：连续值色彩映射
sc = ax2.scatter(x, y, c=continuous, cmap='viridis', s=50, edgecolors='#333333', linewidth=0.3)
cbar = plt.colorbar(sc, ax=ax2)
cbar.set_label('第三维数值', fontsize=9)
ax2.set_xlabel('X 变量')
ax2.set_ylabel('Y 变量')
ax2.set_title('散点 + 色彩映射')

fig.tight_layout()
fig.savefig('scatter_demo.pdf', bbox_inches='tight')
fig.savefig('scatter_demo.png', bbox_inches='tight')
plt.close()
print('[OK] Generated: scatter_demo.pdf, scatter_demo.png')
