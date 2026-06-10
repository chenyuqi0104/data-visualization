"""
热力图 & 混淆矩阵模板 — 相关性矩阵、数值标注、自定义 colormap
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams.update({
    'figure.dpi': 150, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
    'font.size': 10,
})

# ===== 双面板：相关性热力图 + 混淆矩阵 =====
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5))

# --- 左：相关性矩阵 ---
np.random.seed(42)
n_vars = 8
var_names = [f'变量 {chr(65+i)}' for i in range(n_vars)]
# 生成对称正定矩阵模拟相关性
A = np.random.randn(n_vars, n_vars)
corr = np.corrcoef(A)
# 确保对称
corr = (corr + corr.T) / 2

im1 = ax1.imshow(corr, cmap='RdBu_r', vmin=-1, vmax=1, aspect='equal')
ax1.set_xticks(range(n_vars))
ax1.set_yticks(range(n_vars))
ax1.set_xticklabels(var_names, rotation=45, ha='right')
ax1.set_yticklabels(var_names)
ax1.set_title('皮尔逊相关系数矩阵')

# 在格子内标注数值
for i in range(n_vars):
    for j in range(n_vars):
        color = 'white' if abs(corr[i, j]) > 0.6 else 'black'
        ax1.text(j, i, f'{corr[i, j]:.2f}', ha='center', va='center',
                 fontsize=8, color=color)

cbar1 = plt.colorbar(im1, ax=ax1, shrink=0.82)
cbar1.set_label('相关系数', fontsize=9)

# --- 右：混淆矩阵样式 ---
cm = np.array([[45, 2, 1, 0],
               [3, 38, 2, 1],
               [1, 4, 42, 3],
               [0, 1, 3, 48]])
class_names = ['类别 A', '类别 B', '类别 C', '类别 D']

im2 = ax2.imshow(cm, cmap='Blues', aspect='equal')
ax2.set_xticks(range(len(class_names)))
ax2.set_yticks(range(len(class_names)))
ax2.set_xticklabels(class_names, rotation=45, ha='right')
ax2.set_yticklabels(class_names)
ax2.set_xlabel('预测标签')
ax2.set_ylabel('真实标签')
ax2.set_title('混淆矩阵')

for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):
        color = 'white' if cm[i, j] > cm.max() / 2 else 'black'
        percent = cm[i, j] / cm.sum(axis=1)[i] * 100
        ax2.text(j, i, f'{cm[i, j]}\n({percent:.1f}%)', ha='center', va='center',
                 fontsize=8, color=color)

cbar2 = plt.colorbar(im2, ax=ax2, shrink=0.82)
cbar2.set_label('样本数', fontsize=9)

fig.tight_layout()
fig.savefig('heatmap_demo.pdf', bbox_inches='tight')
fig.savefig('heatmap_demo.png', bbox_inches='tight')
plt.close()
print('[OK] Generated: heatmap_demo.pdf, heatmap_demo.png')
