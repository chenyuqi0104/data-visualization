---
name: scientific-figures
description: 绘制科研论文级别的数据图表，支持折线图、散点图、柱状图、热力图、统计图等，自动处理中文字体和高 DPI 输出，生成可直接用于投稿的矢量图和位图
---

# 科研图表绘制

为科研论文、报告、演示创建高质量、可发表级别的图表。

## 启动规则

**每次使用此 Skill 时，必须按顺序执行以下步骤：**

### 1. 环境自检（首次使用或不确定时运行）

运行以下命令检查 Python 环境和关键依赖：

```bash
python -c "
import sys; print(f'Python {sys.version}')
for lib in ['matplotlib', 'numpy', 'scipy', 'PIL', 'matplotlib.font_manager']:
    try:
        __import__(lib)
        print(f'{lib} OK')
    except ImportError:
        print(f'{lib} MISSING')
"
```

如果关键库（matplotlib、numpy）缺失，先安装：`python -m pip install matplotlib numpy scipy pillow`

### 2. 理解需求

向用户确认以下信息（信息不完整时不开始写代码）：
- **图表类型**：折线图 / 散点图 / 柱状图 / 箱线图 / 小提琴图 / 热力图 / 等高线图 / 3D 图 / 示意图 等
- **数据来源**：CSV / Excel / 直接提供数值 / 数学函数生成
- **输出格式**：PDF（矢量，LaTeX Overleaf 推荐）/ SVG（矢量，Word/Web）/ PNG（位图，PPT 推荐）/ TIFF（部分期刊要求）
- **尺寸和比例**：单栏 (3.5in≈9cm) / 双栏 (7in≈18cm) / 自定义；常见比例 4:3 / 16:9 / 黄金比例 1.618:1
- **配色方案**：期刊要求（ColorBrewer / Viridis 系列）或自定义色板
- **特殊要求**：中文字体、子图布局、误差棒、显著性标注、插图箭头、图注语言等

至少提问 2 个关键问题，不要一次性问太多。

### 3. 生成代码

根据用户需求编写 Python 脚本，遵循以下规范：

#### 中文字体配置（必需，当图表含中文时）
```python
import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False
```

#### 全局样式设置
```python
import matplotlib.pyplot as plt
import matplotlib as mpl

# 尺寸和 DPI
FIG_W, FIG_H = 7, 5  # inches
mpl.rcParams.update({
    'figure.dpi': 150,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'font.size': 10,
    'axes.labelsize': 11,
    'axes.titlesize': 12,
    'legend.fontsize': 9,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'lines.linewidth': 1.5,
    'axes.linewidth': 1.0,
})
```

#### 常用色谱
```python
# ColorBrewer 定性色（适合分类对比）
COLORS_SET1 = ['#E41A1C','#377EB8','#4DAF4A','#984EA3','#FF7F00','#FFFF33','#A65628','#F781BF']
# Viridis 连续色（适合数值渐变）
COLORS_VIRIDIS = plt.cm.viridis
# 灰度安全色（适合黑白印刷）
COLORS_GRAY = ['#000000','#666666','#999999','#CCCCCC']
```

#### 保存输出
```python
# 同时保存矢量版和位图版
fig.savefig('figure.pdf', format='pdf', dpi=300, bbox_inches='tight')
fig.savefig('figure.png', format='png', dpi=300, bbox_inches='tight')
# 或者
fig.savefig('figure.svg', format='svg', bbox_inches='tight')
```

### 4. 代码编写后运行

```bash
cd "<工作目录>" && python <脚本名>.py
```

### 5. 展示结果

- 运行成功后，用 Read 工具打开生成的图片（PNG）向用户展示
- 告知用户生成的文件列表和适用场景（PDF 投期刊、PNG 放 PPT 等）

## 各图表类型模板参考

模板脚本位于 `templates/` 目录：
- `templates/line_chart.py` — 折线图（多系列、误差棒）
- `templates/scatter_plot.py` — 散点图（含拟合线、色彩映射）
- `templates/bar_chart.py` — 柱状图（分组、堆叠、误差棒）
- `templates/box_violin.py` — 箱线图/小提琴图
- `templates/heatmap.py` — 热力图/混淆矩阵
- `templates/multi_panel.py` — 多子图组合排版
- `templates/schematic.py` — 示意图（箭头、标注、图形元素）

## 常见期刊尺寸速查

| 期刊 | 单栏宽度 | 双栏宽度 |
|------|---------|---------|
| Nature | 89 mm | 183 mm |
| Science | 55 mm | 115 mm |
| IEEE | 3.5 in (89 mm) | 7 in (178 mm) |
| Elsevier | 90 mm | 190 mm |
| 默认 A4 | ~150 mm | ~150 mm |

## 注意事项

- 优先使用 PDF/SVG 矢量格式投稿
- 颜色图需兼顾灰度显示（用 `plt.cm.Greys` 或设置 `cmap='gray'`）
- 每个图表的字体大小在最终尺寸下不应小于 7pt
- 线条宽度在最终尺寸下不应小于 0.5pt
- 散点图中 marker 大小需根据数据密度调整
- 生成代码前优先检查 `templates/` 是否有匹配的模板
