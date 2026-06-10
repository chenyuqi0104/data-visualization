"""
箱线图 & 小提琴图模板 — 多组对比、显著性标注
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
data_box = [np.random.normal(loc, scale, 100) for loc, scale in
            [(0, 1), (1, 1.2), (2, 0.8), (3, 1.5)]]
labels = ['对照组', '低剂量', '中剂量', '高剂量']

# ===== 双面板：箱线图 + 小提琴图 =====
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# --- 左：箱线图 ---
bp = ax1.boxplot(data_box, labels=labels, patch_artist=True, widths=0.5,
                 showfliers=True, showmeans=True,
                 meanprops=dict(marker='D', markerfacecolor='red', markersize=6))

box_colors = ['#E41A1C', '#377EB8', '#4DAF4A', '#984EA3']
for patch, color in zip(bp['boxes'], box_colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)

# 添加散点叠加
for i, d in enumerate(data_box):
    jitter = np.random.uniform(-0.08, 0.08, len(d))
    ax1.scatter(np.full(len(d), i + 1) + jitter, d, s=8, color='black', alpha=0.3, zorder=3)

# 显著性标注示例
ax1.annotate('**', xy=(1, np.max(data_box[0]) + 0.5), ha='center', fontsize=14)
ax1.annotate('***', xy=(2, np.max(data_box[1]) + 0.5), ha='center', fontsize=14)

ax1.set_ylabel('测量值')
ax1.set_title('箱线图（带散点叠加 + 显著性）')
ax1.grid(axis='y', linestyle='--', alpha=0.3)

# --- 右：小提琴图 ---
vp = ax2.violinplot(data_box, positions=range(1, len(data_box) + 1),
                    showmeans=True, showmedians=True, widths=0.7)

for i, body in enumerate(vp['bodies']):
    body.set_facecolor(box_colors[i])
    body.set_alpha(0.7)
    body.set_edgecolor('black')

ax2.set_xticks(range(1, len(labels) + 1))
ax2.set_xticklabels(labels)
ax2.set_ylabel('测量值')
ax2.set_title('小提琴图')
ax2.grid(axis='y', linestyle='--', alpha=0.3)

fig.tight_layout()
fig.savefig('box_violin_demo.pdf', bbox_inches='tight')
fig.savefig('box_violin_demo.png', bbox_inches='tight')
plt.close()
print('[OK] Generated: box_violin_demo.pdf, box_violin_demo.png')
