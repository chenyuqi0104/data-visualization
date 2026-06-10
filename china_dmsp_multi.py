"""
中国各省夜间灯光强度 — 多年度对比 + 变化分布图（热力图风格）
DMSP/OLS 校正数据 · 1992-2013
"""
import matplotlib.pyplot as plt
import matplotlib as mpl
from matplotlib.gridspec import GridSpec
from matplotlib.colors import Normalize
import numpy as np
import pandas as pd
import geopandas as gpd

# ===== 中文字体 =====
mpl.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams.update({
    'figure.dpi': 200,
    'savefig.dpi': 400,
    'savefig.bbox': 'tight',
    'font.size': 9,
})

BASE = 'C:/Users/24186/Desktop/数据可视化'

# ============================
# 1. 加载数据
# ============================
gdf_prov = gpd.read_file(f'{BASE}/2023map/2023年省级/2023年省级.shp')
gdf_nine = gpd.read_file(f'{BASE}/2023map/九段线/九段线.shp')

df_light = pd.read_excel(
    f'{BASE}/DMSP中国各省份灯光数据（校正后）/DMSP中国各省份灯光数据（校正后）.xlsx',
    header=1
)
cols = df_light.columns.tolist()
prov_col, year_col, dn_col = cols[0], cols[1], cols[2]

# 省份名称映射
name_map = {
    '台湾': '台湾省',
}
df_light['map_name'] = df_light[prov_col].map(name_map).fillna(df_light[prov_col])

# 全局 DN 范围（用于统一色阶）
vmin, vmax = df_light[dn_col].min(), df_light[dn_col].max()

# ============================
# 2. 辅助函数
# ============================
def merge_year(gdf_base, df_light_all, year):
    """合并指定年份数据到地图"""
    yr_data = df_light_all[df_light_all[year_col] == year].copy()
    return gdf_base.merge(yr_data[['map_name', dn_col]],
                          left_on='省', right_on='map_name', how='left')

def plot_china_map(ax, gdf, gdf_nine, vmin, vmax, cmap, title, draw_inset=False):
    """在指定 ax 上绘制中国地图"""
    gdf.plot(ax=ax, column=dn_col, cmap=cmap,
             edgecolor='#cccccc', linewidth=0.15,
             legend=False, vmin=vmin, vmax=vmax,
             missing_kwds={'color': '#ebebeb', 'edgecolor': '#cccccc', 'linewidth': 0.1})

    if gdf_nine is not None and len(gdf_nine) > 0:
        gdf_nine.plot(ax=ax, edgecolor='#666666', linewidth=0.4, facecolor='none', linestyle='--')

    ax.set_xlim(73, 136)
    ax.set_ylim(17, 55)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title(title, fontsize=10, weight='bold', pad=3)

    # 南海小插图
    if draw_inset:
        inset_box = ax.inset_axes([0.69, 0.06, 0.22, 0.25])
        gdf.plot(ax=inset_box, column=dn_col, cmap=cmap,
                 edgecolor='#cccccc', linewidth=0.08,
                 legend=False, vmin=vmin, vmax=vmax,
                 missing_kwds={'color': '#ebebeb', 'edgecolor': '#cccccc', 'linewidth': 0.05})
        if gdf_nine is not None and len(gdf_nine) > 0:
            gdf_nine.plot(ax=inset_box, edgecolor='#666666', linewidth=0.25,
                          facecolor='none', linestyle='--')
        inset_box.set_xlim(105, 122)
        inset_box.set_ylim(2, 24)
        inset_box.set_xticks([])
        inset_box.set_yticks([])
        for sp in inset_box.spines.values():
            sp.set_edgecolor('#999999')
            sp.set_linewidth(0.6)

# ============================
# 3. Figure 1 — 四年度并列对比 (2x2)
# ============================
cmap_main = 'inferno'  # 热力图风格：黑 → 紫红 → 黄白
years_panels = [1992, 1999, 2006, 2013]
titles = ['(a) 1992 年', '(b) 1999 年', '(c) 2006 年', '(d) 2013 年']

fig1, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()

gdf_years = {}
for i, (yr, title) in enumerate(zip(years_panels, titles)):
    gdf_y = merge_year(gdf_prov, df_light, yr)
    gdf_years[yr] = gdf_y
    plot_china_map(axes[i], gdf_y, gdf_nine, vmin, vmax, cmap_main, title, draw_inset=True)

# 共享颜色条
cbar_ax1 = fig1.add_axes([0.22, 0.04, 0.56, 0.018])
norm = Normalize(vmin=vmin, vmax=vmax)
sm = plt.cm.ScalarMappable(cmap=cmap_main, norm=norm)
sm.set_array([])
cb1 = fig1.colorbar(sm, cax=cbar_ax1, orientation='horizontal')
cb1.set_label('DN 值（夜间灯光强度）', fontsize=9)
cb1.ax.tick_params(labelsize=7)

fig1.suptitle('中国各省夜间灯光强度时空分布（热力图风格）',
              y=0.96, fontsize=14, weight='bold')
fig1.text(0.5, 0.01, 'DMSP/OLS 校正数据 · 基于 2023 年行政区划',
          ha='center', fontsize=8, color='#888888', style='italic')

fig1.savefig(f'{BASE}/china_dmsp_4panel.pdf', format='pdf', bbox_inches='tight')
fig1.savefig(f'{BASE}/china_dmsp_4panel.png', format='png', bbox_inches='tight')
plt.close(fig1)
print('[OK] Figure 1: china_dmsp_4panel.pdf / .png')

# ============================
# 4. Figure 2 — 变化量图 (2013 - 1992)
# ============================
gdf_1992 = gdf_years[1992].copy()
gdf_2013 = gdf_years[2013].copy()

gdf_diff = gdf_2013.copy()
gdf_diff['DN_diff'] = gdf_2013[dn_col] - gdf_1992[dn_col]

# 增长百分比
gdf_diff['DN_pct'] = (gdf_diff['DN_diff'] / gdf_1992[dn_col]) * 100

# 变化量色阶（双极色）
vmax_diff = max(abs(gdf_diff['DN_diff'].min()), abs(gdf_diff['DN_diff'].max()))
vmax_diff = np.ceil(vmax_diff)

fig2, (ax_dn, ax_pct) = plt.subplots(1, 2, figsize=(13, 5.5))

# 绝对变化
gdf_diff.plot(ax=ax_dn, column='DN_diff', cmap='RdBu_r',
              edgecolor='#cccccc', linewidth=0.15,
              legend=False, vmin=-vmax_diff, vmax=vmax_diff,
              missing_kwds={'color': '#ebebeb', 'edgecolor': '#cccccc', 'linewidth': 0.1})
if gdf_nine is not None and len(gdf_nine) > 0:
    gdf_nine.plot(ax=ax_dn, edgecolor='#666666', linewidth=0.4, facecolor='none', linestyle='--')
ax_dn.set_xlim(73, 136)
ax_dn.set_ylim(17, 55)
ax_dn.set_xticks([])
ax_dn.set_yticks([])
for spine in ax_dn.spines.values():
    spine.set_visible(False)
ax_dn.set_title('(a) DN 绝对变化量 (2013 - 1992)', fontsize=10, weight='bold', pad=3)

# 增长百分比
vmax_pct = min(gdf_diff['DN_pct'].max(), 500)  # 截断极端值
gdf_diff.plot(ax=ax_pct, column='DN_pct', cmap='RdYlGn',
              edgecolor='#cccccc', linewidth=0.15,
              legend=False, vmin=0, vmax=vmax_pct,
              missing_kwds={'color': '#ebebeb', 'edgecolor': '#cccccc', 'linewidth': 0.1})
if gdf_nine is not None and len(gdf_nine) > 0:
    gdf_nine.plot(ax=ax_pct, edgecolor='#666666', linewidth=0.4, facecolor='none', linestyle='--')
ax_pct.set_xlim(73, 136)
ax_pct.set_ylim(17, 55)
ax_pct.set_xticks([])
ax_pct.set_yticks([])
for spine in ax_pct.spines.values():
    spine.set_visible(False)
ax_pct.set_title('(b) 增长率 (%) (2013 vs 1992)', fontsize=10, weight='bold', pad=3)

# 色条
cbar_a = fig2.add_axes([0.15, 0.93, 0.28, 0.022])
sm_diff = plt.cm.ScalarMappable(cmap='RdBu_r', norm=Normalize(vmin=-vmax_diff, vmax=vmax_diff))
sm_diff.set_array([])
cb_a = fig2.colorbar(sm_diff, cax=cbar_a, orientation='horizontal')
cb_a.set_label('DN 变化量', fontsize=8)
cb_a.ax.tick_params(labelsize=6)

cbar_b = fig2.add_axes([0.55, 0.93, 0.28, 0.022])
sm_pct = plt.cm.ScalarMappable(cmap='RdYlGn', norm=Normalize(vmin=0, vmax=vmax_pct))
sm_pct.set_array([])
cb_b = fig2.colorbar(sm_pct, cax=cbar_b, orientation='horizontal')
cb_b.set_label('增长率 (%)', fontsize=8)
cb_b.ax.tick_params(labelsize=6)

fig2.suptitle('中国夜间灯光强度变化 (1992 -> 2013)',
              y=1.01, fontsize=13, weight='bold')
fig2.text(0.5, 0.02, 'DMSP/OLS 校正数据 · 基于 2023 年行政区划 · RdBu_r / RdYlGn 配色',
          ha='center', fontsize=7.5, color='#888888', style='italic')

fig2.savefig(f'{BASE}/china_dmsp_change.pdf', format='pdf', bbox_inches='tight')
fig2.savefig(f'{BASE}/china_dmsp_change.png', format='png', bbox_inches='tight')
plt.close(fig2)
print('[OK] Figure 2: china_dmsp_change.pdf / .png')

# ============================
# 5. 统计输出
# ============================
print('\n========== 各年统计 ==========')
for yr in years_panels:
    yr_data = df_light[df_light[year_col] == yr][dn_col]
    print(f'{yr}: 均值={yr_data.mean():.2f}, 中位数={yr_data.median():.2f}, '
          f'标准差={yr_data.std():.2f}, 最大={yr_data.max():.2f}')

print('\n========== 增长最快省份 TOP5 ==========')
top5 = gdf_diff.nlargest(5, 'DN_diff')[['省', 'DN_diff', 'DN_pct']]
for _, r in top5.iterrows():
    print(f'  {r["省"]}: +{r["DN_diff"]:.2f} ({r["DN_pct"]:.1f}%)')

print('\n========== 增长最慢省份 BOTTOM5 ==========')
bot5 = gdf_diff.nsmallest(5, 'DN_diff')[['省', 'DN_diff', 'DN_pct']]
for _, r in bot5.iterrows():
    print(f'  {r["省"]}: {r["DN_diff"]:+.2f} ({r["DN_pct"]:.1f}%)')
