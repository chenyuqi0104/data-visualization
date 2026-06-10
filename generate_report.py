"""
生成 Word 报告：科研图表绘制 Skill + 中国夜间灯光案例
"""
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

BASE = 'C:/Users/24186/Desktop/数据可视化'
OUT = os.path.join(BASE, '数据可视化报告.docx')

doc = Document()

# ============================
# 样式设置
# ============================
style = doc.styles['Normal']
style.font.name = 'Microsoft YaHei'
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.5
style.element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')

# 标题样式
for level, (size, bold, color) in {
    1: (22, True, RGBColor(0x1A, 0x1A, 0x2E)),
    2: (16, True, RGBColor(0x2C, 0x6F, 0xCE)),
    3: (13, True, RGBColor(0x1A, 0x1A, 0x2E)),
}.items():
    s = doc.styles[f'Heading {level}']
    s.font.name = 'Microsoft YaHei'
    s.font.size = Pt(size)
    s.font.bold = bold
    s.font.color.rgb = color
    s.element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')

def add_para(text, bold=False, size=11, color=None, align=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Microsoft YaHei'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = color
    if align is not None:
        p.alignment = align
    return p

def add_rich_para(segments):
    """segments: list of (text, bold, size, color)"""
    p = doc.add_paragraph()
    for text, bold, size, color in segments:
        run = p.add_run(text)
        run.font.name = 'Microsoft YaHei'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft YaHei')
        run.font.size = Pt(size)
        run.bold = bold
        if color:
            run.font.color.rgb = color
    return p

def add_table(headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            for run in p.runs:
                run.bold = True
                run.font.size = Pt(10)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = table.rows[r + 1].cells[c]
            cell.text = str(val)
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(10)
    doc.add_paragraph()
    return table

def add_image(path, width_inches=5.5, caption=None):
    if os.path.exists(path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(path, width=Inches(width_inches))
        if caption:
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = cap.add_run(caption)
            r.font.size = Pt(9)
            r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
            r.italic = True
        doc.add_paragraph()
    else:
        add_para(f'[图片缺失: {path}]', size=9, color=RGBColor(0xCC, 0x00, 0x00))

# ============================
# 封面
# ============================
for _ in range(6):
    doc.add_paragraph()

add_para('数据可视化', bold=True, size=32,
         color=RGBColor(0x1A, 0x1A, 0x2E), align=WD_ALIGN_PARAGRAPH.CENTER)
add_para('科研图表绘制 Skill', bold=True, size=20,
         color=RGBColor(0x2C, 0x6F, 0xCE), align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
add_para('基于 Python + Matplotlib 的自动化数据可视化工具', size=14,
         color=RGBColor(0x66, 0x66, 0x66), align=WD_ALIGN_PARAGRAPH.CENTER)
add_para('—— 以中国夜间灯光数据为例 ——', size=12,
         color=RGBColor(0x88, 0x88, 0x88), align=WD_ALIGN_PARAGRAPH.CENTER)

for _ in range(4):
    doc.add_paragraph()

add_para('2026 年 6 月', size=13,
         color=RGBColor(0x66, 0x66, 0x66), align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# ============================
# 目录
# ============================
doc.add_heading('目  录', level=1)
toc_items = [
    '1. 引言',
    '2. Skill 概述',
    '    2.1 什么是 Skill',
    '    2.2 技术架构',
    '    2.3 设计理念',
    '3. 使用方法',
    '4. 图表类型与质量规范',
    '    4.1 支持的图表类型',
    '    4.2 质量规范',
    '5. 案例：中国夜间灯光数据可视化',
    '    5.1 数据说明',
    '    5.2 制图流程',
    '    5.3 成果展示',
    '    5.4 分析结论',
    '6. 总结',
]
for item in toc_items:
    add_para(item, size=11, color=RGBColor(0x33, 0x33, 0x33))

doc.add_page_break()

# ============================
# 1. 引言
# ============================
doc.add_heading('1. 引言', level=1)

add_para('数据可视化是科学研究和数据分析中的核心环节。一张精心制作的图表能够直观揭示数据规律，有力支撑研究结论，同时提升论文的学术表达水平。然而，传统制图工具存在学习门槛高、手动操作繁琐、难以批量处理、中文支持差等问题。')

add_para('本文档介绍一套基于 Python 生态的科研图表自动生成系统（Scientific Figures Skill）。用户仅需用自然语言描述需求，系统即可自动编写代码、运行并输出符合国际期刊标准的高质量图表。下文将从 Skill 架构、使用流程、功能规范以及一个完整的实际案例展开论述。')

# ============================
# 2. Skill 概述
# ============================
doc.add_heading('2. Skill 概述', level=1)

doc.add_heading('2.1 什么是 Skill', level=2)

add_para('科研图表绘制 Skill 是一个运行在 Claude Code 平台上的自动化制图模块。Skill 本质上是一套预定义的 Prompt 指令集，配合可复用的 Python 代码模板，实现在对话界面中完成从「需求输入」到「图表输出」的完整闭环。用户只需在对话框中输入 /scientific-figures 即可激活。')

doc.add_heading('2.2 技术架构', level=2)

add_table(
    ['技术组件', '选型', '说明'],
    [
        ['编程语言', 'Python 3.14', '科学计算生态最为完善'],
        ['核心绑图库', 'Matplotlib 3.9+', '2D/3D 绑图，支持所有图表类型'],
        ['数值计算', 'NumPy', '数组运算、数学函数、随机生成'],
        ['数据处理', 'Pandas', 'CSV/Excel 读写、数据清洗与变换'],
        ['地理信息', 'Geopandas + Fiona', 'Shapefile 加载、投影转换、空间合并'],
        ['图像支持', 'Pillow', '位图读写与格式转换'],
        ['运行平台', 'Claude Code CLI', '对话式交互、脚本执行、文件管理'],
    ]
)

doc.add_heading('2.3 设计理念', level=2)

add_rich_para([
    ('声明式制图：', True, 11, None),
    ('用户只需描述「画什么」（图表类型、数据来源、样式要求），系统负责「怎么画」（代码生成、参数配置、格式导出）。', False, 11, RGBColor(0x4A, 0x4A, 0x60)),
])
add_rich_para([
    ('最佳实践内置：', True, 11, None),
    ('期刊尺寸规范、色盲友好配色、高 DPI 设置、中文字体处理等常见痛点已预先解决，用户无需手动调整。', False, 11, RGBColor(0x4A, 0x4A, 0x60)),
])
add_rich_para([
    ('双格式输出：', True, 11, None),
    ('每次生成同时输出 PDF（矢量，适配 LaTeX 和期刊投稿）和 PNG（位图，适配 PPT 和 Word），满足不同使用场景。', False, 11, RGBColor(0x4A, 0x4A, 0x60)),
])
add_rich_para([
    ('对话式迭代：', True, 11, None),
    ('不满意时直接在对话中给反馈，系统秒级重新生成，极大缩短「初稿→终稿」的迭代周期。', False, 11, RGBColor(0x4A, 0x4A, 0x60)),
])

# ============================
# 3. 使用方法
# ============================
doc.add_heading('3. 使用方法', level=1)

add_para('Skill 的完整使用流程分为五个步骤，每个步骤由 Skill 自动驱动，用户仅需自然语言交互：')

steps = [
    ('环境自检', '一分钟确认就绪',
     'Skill 启动后首先自动检查 Python 环境、核心依赖库（Matplotlib / NumPy / Pandas）、中文字体可用性等，确保运行环境满足制图要求。若缺少依赖，Skill 会给出安装指令。'),
    ('描述需求', '对话式确认',
     '用户以自然语言告知图表需求：类型（折线/散点/柱状/地图等）、数据来源（文件路径或直接提供数值）、输出格式（PDF/SVG/PNG）、尺寸比例、配色偏好、是否需要中文标注、目标期刊等。信息不完整时 Skill 会主动追问。'),
    ('生成代码', '自动编写脚本',
     'Skill 从内置的 7 个模板库中匹配最合适的模板，自动编写完整的 Python 脚本。脚本自动包含：中文字体配置、高 DPI 输出设置、期刊标准尺寸、专业配色方案。对于地图类图表，自动处理九段线、南海插图等细节。'),
    ('运行导出', '一键生成双格式',
     '执行脚本，同时生成 PDF 矢量文件（可无限缩放，适配 LaTeX 投稿）和 PNG 位图文件（400 DPI 高分辨率，适配 PPT/Word/网页嵌入）。'),
    ('迭代优化', '不满意随时改',
     '用户查看效果后可继续用自然语言提出修改意见，例如「换成红蓝对比色」「加上显著性标注」「拆成 2×2 子图」「字体调大一号」等，Skill 即时重新生成。'),
]

for i, (title, sub, desc) in enumerate(steps, 1):
    doc.add_heading(f'步骤 {i:02d}：{title} —— {sub}', level=3)
    add_para(desc)

# ============================
# 4. 图表类型与质量规范
# ============================
doc.add_heading('4. 图表类型与质量规范', level=1)

doc.add_heading('4.1 支持的图表类型', level=2)

add_para('Skill 支持 15 种科研图表，覆盖统计、地理、物理、工程等多领域需求：')

add_table(
    ['#', '类型', '功能要点'],
    [
        ['1', '折线图', '多系列、误差棒、填充区域、双 Y 轴'],
        ['2', '散点图', '分类着色、线性拟合、色彩映射、气泡映射'],
        ['3', '柱状图', '分组、堆叠、误差棒、显著性标注'],
        ['4', '箱线图 & 小提琴图', '多组对比、散点叠加、均值/中位数'],
        ['5', '热力图', '相关性矩阵、混淆矩阵、年度面板'],
        ['6', '地图可视化', '中国省级 Choropleth、九段线、南海插图'],
        ['7', '3D 曲面图', '曲面渲染、等高线投影、色彩映射'],
        ['8', '雷达图', '多指标对比、半透明填充'],
        ['9', '向量场 / 流线图', 'Quiver 向量、Streamplot 流场'],
        ['10', '极坐标曲线', '玫瑰曲线、蝴蝶曲线、心形线、螺旋线'],
        ['11', '瀑布图', '增量分解、正负贡献、累积变化'],
        ['12', '环形图 / 堆叠图', '嵌套环形占比、水平堆叠构成'],
        ['13', '多子图组合', 'GridSpec 布局、ABCD 标注、不均匀分割'],
        ['14', '示意图', '流程图、模块架构、箭头标注'],
        ['15', '统计图', '直方图、核密度估计、Q-Q 图'],
    ]
)

doc.add_heading('4.2 质量规范', level=2)

add_para('所有图表遵循以下质量标准，确保达到国际期刊发表要求：')

add_table(
    ['规范项', '具体要求'],
    [
        ['分辨率', '位图 ≥ 300 DPI（默认 400），矢量优先 PDF'],
        ['字体', '最终尺寸下 ≥ 7pt，轴标签 9–11pt，标题 12pt'],
        ['线宽', '≥ 0.5pt，默认 1.5pt'],
        ['中文', '自动检测 SimHei / Microsoft YaHei'],
        ['配色', 'ColorBrewer / Viridis / Inferno，兼顾色盲友好与灰度打印'],
        ['尺寸', '内置 Nature / Science / IEEE / Elsevier 规范，支持 4:3 / 16:9 / 黄金比例'],
    ]
)

# ============================
# 5. 案例：中国夜间灯光数据
# ============================
doc.add_heading('5. 案例：中国夜间灯光数据可视化', level=1)

doc.add_heading('5.1 数据说明', level=2)

add_rich_para([
    ('灯光数据：', True, 11, None),
    ('DMSP/OLS 校正后夜间灯光影像数据，时间跨度 1992–2013 年，共 749 条记录，覆盖 34 个省级行政区。每个数据点包含省份名称、年份和 DN 值（Digital Number，反映灯光辐射强度，值越大表示夜间人类活动越密集）。', False, 11, RGBColor(0x4A, 0x4A, 0x60)),
])

add_rich_para([
    ('地图数据：', True, 11, None),
    ('2023 年中国省级行政区划矢量数据（Shapefile 格式），含省级边界（34 个省级行政单位）、国界线、九段线三个图层。', False, 11, RGBColor(0x4A, 0x4A, 0x60)),
])

doc.add_heading('5.2 制图流程', level=2)

flow_steps = [
    '数据加载：使用 Pandas 读取 Excel 格式的灯光数据，Geopandas 加载 Shapefile 矢量地图。',
    '省名对齐：灯光数据中的「台湾」与地图中的「台湾省」进行映射对齐，使用 Pandas merge 完成属性关联。',
    '配色选择：主图使用 Inferno 热力图配色（黑→紫红→橙黄渐变），模拟夜光视觉；变化图使用 RdBu_r（红蓝双极，突出正负变化）和 RdYlGn（红黄绿，突出增长幅度）。',
    '地理细节：九段线以灰色虚线标注，右下角嵌入南海诸岛缩略图，主图范围限定于 73°E–136°E / 17°N–55°N。',
    '多图布局：使用 Matplotlib GridSpec 实现不规则子图排列，统一色阶便于跨年对比。',
]
for i, s in enumerate(flow_steps, 1):
    add_rich_para([
        (f'{i}. ', True, 11, RGBColor(0x2C, 0x6F, 0xCE)),
        (s, False, 11, RGBColor(0x4A, 0x4A, 0x60)),
    ])

doc.add_heading('5.3 成果展示', level=2)

add_image(os.path.join(BASE, 'china_dmsp_map.png'), width_inches=5.0,
          caption='图 1：中国各省夜间灯光强度分布（2013 年）。Inferno 热力图配色，颜色越亮表示 DN 值越高、夜间人类活动越密集。右下角嵌入南海诸岛缩略图，九段线以灰色虚线标注。')

add_image(os.path.join(BASE, 'china_dmsp_4panel.png'), width_inches=5.2,
          caption='图 2：四年度灯光强度时空对比（1992 / 1999 / 2006 / 2013）。统一 Inferno 色阶，可直接横向对比。')

add_image(os.path.join(BASE, 'china_dmsp_change.png'), width_inches=5.2,
          caption='图 3：灯光强度变化分析（1992 到 2013）。(a) 绝对变化量；(b) 增长率百分比。')

doc.add_heading('5.4 分析结论', level=2)

add_table(
    ['指标', '1992 年', '2013 年', '变化'],
    [
        ['全国 DN 总和', '179.8', '324.9', '+80.7%'],
        ['全国 DN 均值', '5.29', '9.56', '+80.7%'],
        ['全国 DN 中位数', '1.08', '4.19', '+287.9%'],
        ['最高值省份', '香港 47.96', '澳门 51.05', '——'],
    ]
)

add_para('从上述数据可以得出以下核心结论：')

findings = [
    '整体增长显著：1992–2013 年间，中国整体夜间灯光强度增长约 81%，与同期经济高速增长和快速城镇化趋势一致。',
    '空间分布不均衡：东部沿海（华东 均值 13.5、华北 均值 11.6）灯光强度远高于中西部（西南 均值 1.4、西北 均值 1.7），呈现典型的「沿海—内陆」梯度衰减格局。',
    '追赶效应与绝对差距并存：中位数增速（288%）远高于均值（81%），表明低 DN 省份相对追赶效应显著，但绝对量级差距仍在扩大。',
    '增长极高度集中：增长最快的省份集中在长三角（上海 +22.5、江苏 +11.2）和珠三角地区，西部省份（青海 +0.11、新疆 +0.35）绝对增量极低。',
    '区域分化趋势：东部核心城市群的灯光强度趋近饱和，而中西部正处于快速上升通道，这种时空演变模式与中国经济发展格局高度吻合。',
]
for i, f in enumerate(findings, 1):
    add_rich_para([
        (f'{i}. ', True, 11, RGBColor(0x2C, 0x6F, 0xCE)),
        (f, False, 11, RGBColor(0x4A, 0x4A, 0x60)),
    ])

# ============================
# 6. 总结
# ============================
doc.add_heading('6. 总结', level=1)

add_para('本文档系统介绍了科研图表绘制 Skill 的技术架构、使用流程和图表质量规范，并以中国 1992–2013 年 DMSP/OLS 夜间灯光数据为案例，展示了从数据加载、省名对齐、地图绘制到多年度对比分析的全流程自动化制图能力。')

add_para('该 Skill 的核心价值在于：将科研制图中繁琐的技术细节（字体配置、DPI 设置、期刊尺寸适配、色盲友好配色）封装为自动化流程，让研究人员得以将精力聚焦于数据分析和科学发现本身。对话式交互模式进一步降低了使用门槛——无需编写代码，只需用自然语言描述需求即可获得符合国际期刊发表标准的高质量图表。')

add_rich_para([
    ('未来展望：', True, 11, RGBColor(0x2C, 0x6F, 0xCE)),
    ('可将该 Skill 拓展至更多数据格式（NetCDF、HDF5）、增加交互式图表（Plotly）、集成统计检验自动标注等功能，持续提升科研可视化的效率与质量。', False, 11, RGBColor(0x4A, 0x4A, 0x60)),
])

# ============================
# 保存
# ============================
doc.save(OUT)
print(f'[OK] Saved: {OUT}')
