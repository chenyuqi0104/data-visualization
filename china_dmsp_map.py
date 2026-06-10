"""
中国省份夜间灯光强度分布图（DMSP/OLS 校正数据，2013年）
基于 2023 年省级行政区划 shp 数据
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.patches as mpatches
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.colorbar import ColorbarBase
import numpy as np
import pandas as pd
import geopandas as gpd

# ===== 中文字体 =====
mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False

# ===== 高 DPI 输出 =====
mpl.rcParams.update({
    'figure.dpi': 200,
    'savefig.dpi': 400,
    'savefig.bbox': 'tight',
    'font.size': 10,
})

BASE = 'C:/Users/24186/Desktop/数据可视化'

# ============================
# 1. 加载数据
# ============================

# 省份地图
gdf_prov = gpd.read_file(f'{BASE}/2023map/2023年省级/2023年省级.shp')

# 九段线
gdf_nine = gpd.read_file(f'{BASE}/2023map/九段线/九段线.shp')

# 国界（如有）
import os
border_path = f'{BASE}/2023map/国界/国家矢量.shp'
gdf_border = gpd.read_file(border_path) if os.path.exists(border_path) else None

# DMSP 灯光数据
df_light = pd.read_excel(
    f'{BASE}/DMSP中国各省份灯光数据（校正后）/DMSP中国各省份灯光数据（校正后）.xlsx',
    header=1
)
cols = df_light.columns.tolist()
prov_col, year_col, dn_col = cols[0], cols[1], cols[2]

# 取最新年份 2013
data = df_light[df_light[year_col] == 2013].copy()

# ============================
# 2. 省份名称对齐
# ============================
name_map = {
    '台湾': '台湾省',
    '香港特别行政区': '香港特别行政区',
    '澳门特别行政区': '澳门特别行政区',
}
data['map_name'] = data[prov_col].map(name_map).fillna(data[prov_col])

# 合并
gdf = gdf_prov.merge(data[['map_name', dn_col]],
                     left_on='省', right_on='map_name', how='left')

# ============================
# 3. 配色方案
# ============================
# 自定义暗色 → 亮色渐变（模拟夜光）
colors_glow = [
    (0.02, 0.02, 0.08),   # 极低：深紫黑
    (0.05, 0.05, 0.25),   # 低
    (0.10, 0.08, 0.45),   # 中低
    (0.18, 0.12, 0.55),   # 中
    (0.30, 0.25, 0.65),   # 中高
    (0.50, 0.55, 0.20),   # 较高：黄绿
    (0.85, 0.75, 0.10),   # 高：金黄
    (1.00, 0.95, 0.15),   # 极高：亮黄
]
cmap_glow = LinearSegmentedColormap.from_list('nightlight', colors_glow, N=256)

# ============================
# 4. 绘制主图
# ============================
fig, ax = plt.subplots(figsize=(10, 8))

# 南海诸岛插图位置（右下角）
ax_inset = fig.add_axes([0.73, 0.12, 0.18, 0.22])

# --- 主图 ---
gdf.plot(
    ax=ax,
    column=dn_col,
    cmap=cmap_glow,
    edgecolor='#555555',
    linewidth=0.25,
    legend=False,
    missing_kwds={'color': '#1a1a2e', 'edgecolor': '#444444', 'linewidth': 0.2},
)

# 九段线
if gdf_nine is not None and len(gdf_nine) > 0:
    gdf_nine.plot(ax=ax, edgecolor='#888888', linewidth=0.6, facecolor='none', linestyle='--')

# 国界
if gdf_border is not None and len(gdf_border) > 0:
    gdf_border.plot(ax=ax, edgecolor='#cccccc', linewidth=0.8, facecolor='none')

# --- 南海插图 ---
gdf.plot(
    ax=ax_inset,
    column=dn_col,
    cmap=cmap_glow,
    edgecolor='#555555',
    linewidth=0.15,
    legend=False,
    missing_kwds={'color': '#1a1a2e', 'edgecolor': '#444444', 'linewidth': 0.1},
)
if gdf_nine is not None and len(gdf_nine) > 0:
    gdf_nine.plot(ax=ax_inset, edgecolor='#888888', linewidth=0.4, facecolor='none', linestyle='--')

# 南海插图范围
ax_inset.set_xlim(105, 122)
ax_inset.set_ylim(2, 24)
ax_inset.set_xticks([])
ax_inset.set_yticks([])
# 插图边框
for spine in ax_inset.spines.values():
    spine.set_edgecolor('#777777')
    spine.set_linewidth(0.8)

# 主图范围
ax.set_xlim(73, 136)
ax.set_ylim(17, 55)
ax.set_xticks([])
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)

# ============================
# 5. 颜色条（自定义）
# ============================
cbar_ax = fig.add_axes([0.18, 0.10, 0.35, 0.025])
cb = ColorbarBase(
    cbar_ax, cmap=cmap_glow, orientation='horizontal',
    norm=mpl.colors.Normalize(vmin=gdf[dn_col].min(), vmax=gdf[dn_col].max())
)
cb.set_label('DN 值（夜间灯光强度）', fontsize=9, color='#333333')
cb.ax.tick_params(labelsize=7, colors='#555555')

# ============================
# 6. 标题 & 标注
# ============================
fig.text(0.5, 0.92, '中国各省份夜间灯光强度分布',
         ha='center', fontsize=15, weight='bold')
fig.text(0.5, 0.88, 'DMSP/OLS 校正后数据 · 2013 年 · 基于 2023 年行政区划',
         ha='center', fontsize=9, color='#666666', style='italic')

# 数据来源标注
fig.text(0.98, 0.04, '数据来源：DMSP/OLS Nighttime Lights (校正后)\n'
                      '底图：2023 年省级行政区划',
         ha='right', fontsize=6.5, color='#999999', style='italic')

# 缺失数据说明
missing_provs = gdf[gdf[dn_col].isna()]['省'].tolist()
if missing_provs:
    fig.text(0.02, 0.04, f'注：{", ".join(missing_provs)} 缺少灯光数据',
             fontsize=6.5, color='#999999')

# ============================
# 7. 输出
# ============================
fig.savefig(f'{BASE}/china_dmsp_map.pdf', format='pdf', bbox_inches='tight')
fig.savefig(f'{BASE}/china_dmsp_map.png', format='png', bbox_inches='tight')
plt.close()
print('[OK] Generated: china_dmsp_map.pdf, china_dmsp_map.png')

# 输出统计信息
print(f'\nDN 值范围: {gdf[dn_col].min():.2f} ~ {gdf[dn_col].max():.2f}')
print(f'均值: {gdf[dn_col].mean():.2f}, 中位数: {gdf[dn_col].median():.2f}')
top5 = gdf.nlargest(5, dn_col)[['省', dn_col]]
print(f'\n灯光强度 TOP5:')
for _, row in top5.iterrows():
    print(f'  {row["省"]}: {row[dn_col]:.2f}')
