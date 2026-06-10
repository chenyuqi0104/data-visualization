"""
柱状图模板 — 分组柱状图、堆叠柱状图、带误差棒
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams.update({
    'figure.dpi': 150, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
    'font.size': 10, 'axes.labelsize': 11, 'axes.titlesize': 12,
    'legend.fontsize': 9,
})

# ===== 数据 =====
categories = ['样本 A', '样本 B', '样本 C', '样本 D']
group1 = [23, 45, 56, 78]
group2 = [19, 38, 47, 62]
group3 = [15, 29, 37, 51]
err1 = [3, 4, 5, 6]
err2 = [3, 3, 4, 5]
err3 = [2, 3, 4, 4]

# ===== 双面板：分组 + 堆叠 =====
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# --- 左：分组柱状图 ---
x = np.arange(len(categories))
width = 0.25
colors = ['#E41A1C', '#377EB8', '#4DAF4A']

bars1 = ax1.bar(x - width, group1, width, yerr=err1, capsize=3,
                color=colors[0], edgecolor='white', linewidth=0.5, label='方法 1')
bars2 = ax1.bar(x, group2, width, yerr=err2, capsize=3,
                color=colors[1], edgecolor='white', linewidth=0.5, label='方法 2')
bars3 = ax1.bar(x + width, group3, width, yerr=err3, capsize=3,
                color=colors[2], edgecolor='white', linewidth=0.5, label='方法 3')

ax1.set_xticks(x)
ax1.set_xticklabels(categories)
ax1.set_ylabel('数值')
ax1.set_title('分组柱状图（带误差棒）')
ax1.legend()
ax1.grid(axis='y', linestyle='--', alpha=0.3)

# --- 右：堆叠柱状图 ---
ax2.bar(categories, group1, color=colors[0], edgecolor='white', label='方法 1')
ax2.bar(categories, group2, bottom=group1, color=colors[1], edgecolor='white', label='方法 2')
bottom_top = np.array(group1) + np.array(group2)
ax2.bar(categories, group3, bottom=bottom_top, color=colors[2], edgecolor='white', label='方法 3')

ax2.set_ylabel('累计数值')
ax2.set_title('堆叠柱状图')
ax2.legend()
ax2.grid(axis='y', linestyle='--', alpha=0.3)

fig.tight_layout()
fig.savefig('bar_chart_demo.pdf', bbox_inches='tight')
fig.savefig('bar_chart_demo.png', bbox_inches='tight')
plt.close()
print('[OK] Generated: bar_chart_demo.pdf, bar_chart_demo.png')
