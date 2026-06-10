"""
折线图模板 — 多系列、误差棒、双 Y 轴
可直接运行: python line_chart.py
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import numpy as np

# ===== 中文字体 =====
mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False

# ===== 样式 =====
mpl.rcParams.update({
    'figure.dpi': 150, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
    'font.size': 10, 'axes.labelsize': 11, 'axes.titlesize': 12,
    'legend.fontsize': 9, 'xtick.labelsize': 9, 'ytick.labelsize': 9,
    'lines.linewidth': 1.5, 'axes.linewidth': 1.0,
})

# ===== 数据 =====
x = np.linspace(0, 10, 50)
y1 = np.sin(x) + np.random.normal(0, 0.05, len(x))
y2 = np.cos(x) + np.random.normal(0, 0.05, len(x))
err1, err2 = 0.08 * np.ones(len(x)), 0.08 * np.ones(len(x))

# ===== 绑图 =====
fig, ax = plt.subplots(figsize=(7, 4.5))
colors = ['#E41A1C', '#377EB8']

ax.fill_between(x, y1 - err1, y1 + err1, color=colors[0], alpha=0.15)
ax.fill_between(x, y2 - err2, y2 + err2, color=colors[1], alpha=0.15)
ax.plot(x, y1, color=colors[0], label='方法 A', marker='o', markersize=3, markevery=3)
ax.plot(x, y2, color=colors[1], label='方法 B', marker='s', markersize=3, markevery=3)

ax.set_xlabel('时间 (s)')
ax.set_ylabel('归一化强度')
ax.set_title('信号响应对比')
ax.legend(frameon=True, fancybox=False, edgecolor='#cccccc')
ax.set_xlim(0, 10)
ax.grid(True, linestyle='--', alpha=0.4)

fig.savefig('line_chart_demo.pdf', bbox_inches='tight')
fig.savefig('line_chart_demo.png', bbox_inches='tight')
plt.close()
print('[OK] Generated: line_chart_demo.pdf, line_chart_demo.png')
