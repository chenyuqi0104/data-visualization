# 数据可视化 — 科研图表绘制项目

## 项目概述

基于 Python + Matplotlib 的科研数据可视化项目，包含一个自定义 Skill（scientific-figures）和 DMSP 中国夜间灯光数据的地图可视化案例。

## 目录结构

```
数据可视化/
├── CLAUDE.md                          # 本文件
├── index.html                         # Skill 展示网页
├── report.html                        # 数据可视化分析报告（HTML）
├── 数据可视化报告.docx                  # 数据可视化分析报告（Word）
├── poster.png / poster.pdf            # Skill 介绍海报
│
├── 2023map/                           # 地图数据（2023年行政区划）
│   ├── 2023年省级/2023年省级.shp       # 省级边界
│   ├── 九段线/九段线.shp               # 九段线
│   └── 国界/国家矢量.shp               # 国界线
│
├── DMSP中国各省份灯光数据（校正后）/     # 灯光数据
│   └── DMSP中国各省份灯光数据（校正后）.xlsx  # 1992-2013 年 34 省 DN 值
│
├── .claude/skills/scientific-figures/ # Skill 定义
│   ├── SKILL.md                       # Skill 主文件
│   └── templates/                     # 7 个 Python 模板
│       ├── line_chart.py              # 折线图
│       ├── scatter_plot.py            # 散点图
│       ├── bar_chart.py               # 柱状图
│       ├── box_violin.py              # 箱线图 & 小提琴图
│       ├── heatmap.py                 # 热力图
│       ├── multi_panel.py             # 多子图组合
│       └── schematic.py               # 示意图
│
├── china_dmsp_map.py                  # 单年地图脚本
├── china_dmsp_multi.py                # 多年度 + 变化图脚本
├── extra_figures.py                   # 额外图表（3D/雷达/向量场/极坐标/瀑布/环形）
├── poster.py                          # 海报生成脚本
├── generate_report.py                 # Word 报告生成脚本
│
├── china_dmsp_map.png/pdf             # 单年地图输出
├── china_dmsp_4panel.png/pdf          # 四年度对比输出
├── china_dmsp_change.png/pdf          # 变化分析输出
├── fig_3d_surface.png                 # 3D 曲面图
├── fig_radar.png                      # 雷达图
├── fig_vector_field.png               # 向量场图
├── fig_polar_curves.png               # 极坐标曲线
├── fig_waterfall.png                  # 瀑布图
├── fig_donut_stacked.png              # 环形图
│
└── *_demo.png/pdf                     # 模板 Demo 输出
```

## Python 环境

- Python 3.14.5 (C:/Python314/python)
- Windows 11，路径使用正斜杠 `/` 或原始反斜杠

### 核心依赖

```
matplotlib  numpy  pandas  geopandas  openpyxl  pillow  python-docx
```

安装或检查：
```bash
python -c "for l in ['matplotlib','numpy','pandas','geopandas','openpyxl','PIL','docx']: print(f'{l}: OK' if __import__(l) and True else 'MISSING')"
```

## 常用命令

### 生成地图图表
```bash
cd "C:/Users/24186/Desktop/数据可视化" && python china_dmsp_map.py     # 单年地图
cd "C:/Users/24186/Desktop/数据可视化" && python china_dmsp_multi.py   # 四年度+变化
```

### 生成额外图表
```bash
cd "C:/Users/24186/Desktop/数据可视化" && python extra_figures.py
```

### 生成海报
```bash
cd "C:/Users/24186/Desktop/数据可视化" && python poster.py
```

### 生成 Word 报告
```bash
cd "C:/Users/24186/Desktop/数据可视化" && python generate_report.py
```

### 运行模板 Demo
```bash
cd "C:/Users/24186/Desktop/数据可视化" && python .claude/skills/scientific-figures/templates/<模板名>.py
```

## Skill 使用说明

Skill 位于 `.claude/skills/scientific-figures/`，激活方式：
1. 用户在对话中输入 `/scientific-figures`
2. 或直接描述图表需求，由 Claude 判断是否调用

Skill 启动后按 5 步流程：环境自检 → 描述需求 → 生成代码 → 运行导出 → 迭代优化。

## 关键约定

- **中文字体**：优先 SimHei，回退 Microsoft YaHei，通过 `rcParams['font.sans-serif']` 配置
- **输出格式**：每次同时生成 PDF（矢量）和 PNG（400dpi 位图）
- **配色**：ColorBrewer 定性色 / Viridis & Inferno 连续色 / RdBu_r 双极色
- **期刊尺寸**：单栏 89mm（3.5in）、双栏 183mm（7in）
- **命令使用 python 而不是 python3**（Windows 环境没有 python3）
- **打印输出避免 emoji**（GBK 编码不支持）

## 数据说明

- 灯光数据：DMSP/OLS 校正后，34 省 × 22 年（1992-2013），DN 值范围 0.01~51.05
- 地图数据：2023 年省级行政区划，EPSG 未指定（需检查投影）
- 省名对齐：灯光数据中「台湾」需映射为地图中的「台湾省」
