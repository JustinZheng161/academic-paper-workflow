# =========================================================================================
# ====================================== 1. 库的导入 =========================================
# =========================================================================================
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['axes.unicode_minus'] = False
import matplotlib
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
# =========================================================================================
# ====================================== 2.颜色库 =========================================
# =========================================================================================
COLOR_SCHEMES = {
    1: {'Agri': '#67001f', 'Urban': '#b2182b', 'Mixed': '#f4a582', 'Undev': '#fddbc7'},
    2: {'Agri': '#08306b', 'Urban': '#2171b5', 'Mixed': '#6baed6', 'Undev': '#c6dbef'},
    3: {'Agri': '#00441b', 'Urban': '#238b45', 'Mixed': '#74c476', 'Undev': '#c7e9c0'},
    4: {'Agri': '#3f007d', 'Urban': '#6a51a3', 'Mixed': '#9e9ac8', 'Undev': '#dadaeb'},
    5: {'Agri': '#7f2704', 'Urban': '#d94801', 'Mixed': '#fd8d3c', 'Undev': '#fdd0a2'},
    6: {'Agri': '#253494', 'Urban': '#2c7fb8', 'Mixed': '#41b6c4', 'Undev': '#a1dab4'},
    7: {'Agri': '#49006a', 'Urban': '#ae017e', 'Mixed': '#f768a1', 'Undev': '#fcc5c0'},
    8: {'Agri': '#4d342e', 'Urban': '#795548', 'Mixed': '#a1887f', 'Undev': '#d7ccc8'},
    9: {'Agri': '#000000', 'Urban': '#525252', 'Mixed': '#969696', 'Undev': '#d9d9d9'},
    10: {'Agri': '#b2182b', 'Urban': '#d6604d', 'Mixed': '#4393c3', 'Undev': '#2166ac'},
    11: {'Agri': '#004d40', 'Urban': '#00897b', 'Mixed': '#4db6ac', 'Undev': '#b2dfdb'},
    12: {'Agri': '#a50026', 'Urban': '#d73027', 'Mixed': '#fdae61', 'Undev': '#fee08b'},
    13: {'Agri': '#7209b7', 'Urban': '#f72585', 'Mixed': '#4cc9f0', 'Undev': '#4895ef'},
    14: {'Agri': '#264653', 'Urban': '#2a9d8f', 'Mixed': '#e9c46a', 'Undev': '#f4a261'},
    15: {'Agri': '#1b4332', 'Urban': '#2d6a4f', 'Mixed': '#52b788', 'Undev': '#95d5b2'},
    16: {'Agri': '#4a0404', 'Urban': '#720026', 'Mixed': '#ce4257', 'Undev': '#ff7f51'},
    17: {'Agri': '#1a237e', 'Urban': '#3949ab', 'Mixed': '#7986cb', 'Undev': '#c5cae9'},
    18: {'Agri': '#33691e', 'Urban': '#689f38', 'Mixed': '#aed581', 'Undev': '#dcedc8'},
    19: {'Agri': '#3e2723', 'Urban': '#6d4c41', 'Mixed': '#a1887f', 'Undev': '#d7ccc8'},
    20: {'Agri': '#263238', 'Urban': '#455a64', 'Mixed': '#78909c', 'Undev': '#cfd8dc'}
}
#土地利用类型顺序
LAND_USES = ['Agri', 'Urban', 'Mixed', 'Undev']
SELECTED_SCHEME_ID = 1 #选择配色方案
PALETTE = COLOR_SCHEMES[SELECTED_SCHEME_ID]  # 获取配色方案
# =========================================================================================
# ====================================== 3.图表配置 =========================================
# =========================================================================================
#定义图表配置，包含各类指标的绘图范围和标签
FIGURE_CONFIG = {
    'Frequency': {
        'Range': (0.5, 6.5),  #X轴显示范围
        'Label': 'Frequency, events/yr'  #标注文本
    },
    'Duration': {
        'Range': (2, 12),
        'Label': 'Duration, days/event'
    },
    'Intensity': {
        'Range': (0, 11),
        'Label': 'Intensity, °C/event'
    },
    'Cumulative': {
        'Range': (0, 220),
        'Label': 'Cumulative Intensity, °C-days/yr'
    },
    'Frequency_Trend': {
        'Range': (-0.2, 0.3),
        'Label': 'Frequency trend, events/yr/yr'
    },
    'Duration_Trend': {
        'Range': (-0.2, 0.4),
        'Label': 'Duration trend, days/event/yr'
    },
    'Intensity_Trend': {
        'Range': (-0.15, 0.15),
        'Label': 'Intensity trend, °C/event/yr'
    },
    'Cumulative_Trend': {
        'Range': (-6, 10),
        'Label': 'Cumulative Intensity trend, °C-days/yr/yr'
    }
}
# 定义每一行的绘图配置
rows_config = [
    ('Frequency',#读取哪种指标的数据。用于绘制左侧列的山脊图
     'Frequency_Trend',#用于绘制中间列的山脊图以及右侧列的散点图
     'A',#子图编号
     'E'#子图编号
     ),
    ('Duration', 'Duration_Trend', 'B', 'F'),
    ('Intensity', 'Intensity_Trend', 'C', 'G'),
    ('Cumulative', 'Cumulative_Trend', 'D', 'H')
]
# =========================================================================================
# ====================================== 4.山脊图绘制函数=========================================
# =========================================================================================
def plot_ridge_column_from_data(ax, df_subset, config_stats, is_trend=False):
    x_range = config_stats['Range']  #从配置中获取X轴范围
    x_grid = np.linspace(x_range[0], x_range[1], 500)  # 创建X轴的线性网格点，用于平滑曲线
    y_offset_step = 2  #设置每个山脊图之间的垂直间距步长
    base_y_ahw = 1  #设置上方的基准Y坐标
    base_y_rhw = -1  #设置下方的基准Y坐标
    # --- 上半部分---
    for i, lu in enumerate(LAND_USES):  # 遍历土地利用类型，用于堆叠绘图
        # 获取该土地类型的 AHW 数据
        data_vals = df_subset[df_subset['LandUse'] == lu]['AHW'].values
        if len(data_vals) == 0: continue  # 如果没有数据则跳过当前循环
        #计算均值
        calculated_mean = np.mean(data_vals)
        # 使用高斯核密度估计数据分布
        kde = gaussian_kde(data_vals)
        y_density = kde(x_grid)  # 计算网格点上的密度值
        #归一化高度以便堆叠显示
        y_density = y_density / y_density.max() *2
        current_base = base_y_ahw + i * y_offset_step  # 计算当前曲线的基准Y位置
        ax.plot(x_grid, current_base + y_density, color=PALETTE[lu], lw=2)  #绘制密度曲线轮廓
        ax.hlines(current_base, x_range[0], x_range[1], color=PALETTE[lu], lw=2, alpha=0.5)  #绘制基准水平线
        # 绘制计算出的均值线
        mean_density_val = kde(calculated_mean)
        y_at_mean = current_base + (mean_density_val / kde(data_vals).max() * 0.8)  #计算均值竖线的顶部Y坐标
        if isinstance(y_at_mean, np.ndarray):  # 检查是否为数组类型
            y_at_mean = y_at_mean[0]  # 如果是数组，取第一个元素
        ax.vlines(calculated_mean, current_base, y_at_mean, color='grey', linestyle=':', lw=1.5)  #绘制均值虚线
        #标注计算出的均值
        fmt = "{:.3f}" if is_trend else "{:.1f}"
        if 'Cumulative' in config_stats['Label'] and not is_trend: fmt = "{:.0f}"
        ax.text(x_range[1],
                current_base + 0.15,
                fmt.format(calculated_mean),
                ha='right',
                va='bottom',
                fontsize=12,
                color='grey')
    # --- 下半部分---
    for i, lu in enumerate(LAND_USES):  # 遍历土地利用类型
        data_vals = df_subset[df_subset['LandUse'] == lu]['RHW'].values  # 筛选特定土地利用类型的数值
        if len(data_vals) == 0: continue  # 如果没有数据则跳过
        #计算均值
        calculated_mean = np.mean(data_vals)
        kde = gaussian_kde(data_vals)  #核密度估计
        y_density = kde(x_grid)  #计算密度曲线
        y_density = y_density / y_density.max() * 0.8  # 归一化高度
        current_base = base_y_rhw - i * y_offset_step  #计算当前RHW曲线的基准Y位置（向下延伸）
        ax.fill_between(x_grid, current_base, current_base + y_density, color=PALETTE[lu], alpha=0.7)  # 填充曲线下方区域
        ax.plot(x_grid, current_base + y_density, color='black', lw=0.5)  # 绘制黑色轮廓线
        ax.hlines(current_base, x_range[0], x_range[1], color='black', lw=0.5)  # 绘制黑色水平基准线
        # 均值线
        mean_density_val = kde(calculated_mean)  # 获取均值处密度
        y_at_mean = current_base + (mean_density_val / kde(data_vals).max() * 0.8)  # 计算均值线高度
        if isinstance(y_at_mean, np.ndarray):  # 检查数据类型
            y_at_mean = y_at_mean[0]  # 转换为标量
        ax.vlines(calculated_mean, current_base, y_at_mean, color='black', linestyle=':', lw=1.5)  #绘制均值虚线
        # 标注计算出的均值
        fmt = "{:.3f}" if is_trend else "{:.1f}"
        if 'Cumulative' in config_stats['Label'] and not is_trend: fmt = "{:.0f}"
        ax.text(x_range[0],
                current_base + 0.15,
                fmt.format(calculated_mean),
                ha='left',
                va='bottom',
                fontsize=12,
                color='black')
        # 标签
        if 'Frequency' in config_stats['Label']:
            ax.text(x_range[1] * 0.8,
                    current_base + 0.2,
                    lu,
                    color=PALETTE[lu],
                    fontsize=12,
                    fontweight='bold',
                    ha='right')
    # 设置子图标题
    ax.set_title(config_stats['Label'], loc='left', fontsize=14)
    ax.set_xlim(x_range)  # 设置X轴范围
    ax.set_yticks([])  # 隐藏Y轴刻度
    #计算X轴的总跨度
    x_span = x_range[1] - x_range[0]
    #设置偏移比例
    offset_ratio = 0.08
    # 计算X坐标位置
    x_text_pos = x_range[0] - (x_span * offset_ratio)
    #添加标注
    ax.text(x_text_pos,
            base_y_ahw + 1.5 * y_offset_step,
            'AHW',
            rotation=90,
            va='center',
            fontsize=14,
            color='grey')
    ax.text(x_text_pos,
            base_y_rhw - 1.5 * y_offset_step,
            'RHW',
            rotation=90,
            va='center',
            fontsize=14,
            color='black')
    plt.setp(ax.get_xticklabels(), fontsize=12)
    ax.spines['bottom'].set_linewidth(1.5)  #图框粗细
    #设置刻度线的粗细和长度
    ax.tick_params(axis='x', width=1.5, length=3)
    ax.spines['top'].set_visible(False)  #去掉顶部边框
    ax.spines['right'].set_visible(False)  #去掉右侧边框
    ax.spines['left'].set_visible(False)  #去掉左侧边框
# =========================================================================================
# ====================================== 5.散点图的函数=========================================
# =========================================================================================
def plot_scatter_column_from_data(ax, df_subset, key_trend):
    for lu in LAND_USES:  # 遍历所有土地利用类型
        subset = df_subset[df_subset['LandUse'] == lu]  # 筛选当前类型的数据
        xs = subset['AHW'].values  #获取X轴数据
        ys = subset['RHW'].values  #获取Y轴数据
        #绘制散点
        ax.scatter(xs,
                   ys,
                   c=PALETTE[lu],
                   s=15,
                   alpha=0.8,
                   edgecolors='none')
    #计算1:1线
    lims = [
        np.min([ax.get_xlim(), ax.get_ylim()]),  #获取最小值
        np.max([ax.get_xlim(), ax.get_ylim()]),  #获取最大值
    ]
    ax.plot(lims, lims, 'k-', alpha=0.75, zorder=0)  #绘制1:1对角线
    # 标注文本
    ax.text(lims[0] * 0.8,
            lims[0] * 0.8,
            '1:1',
            fontsize=12,
            rotation=45)
    ax.set_xlabel('AHW trend', fontsize=14)  #设置X轴标题
    ax.set_ylabel('RHW trend', fontsize=14)  #设置Y轴标题
    ax.spines['bottom'].set_linewidth(1.5)  #图框粗细
    ax.spines['left'].set_linewidth(1.5)  # 图框粗细
    #设置刻度线的粗细和长度
    ax.tick_params(axis='x', width=1.5, length=3)
    if 'Frequency' in key_trend:  # 如果是Frequency
        for i, lu in enumerate(reversed(LAND_USES)):  # 遍历添加图例文字
            ax.text(0.95,
                    0.1 + i * 0.07,
                    lu,
                    transform=ax.transAxes,
                    color=PALETTE[lu],
                    ha='right',
                    fontsize=12,
                    fontweight='bold')
    #去掉上边框
    ax.spines['top'].set_visible(False)
    #去掉右边框
    ax.spines['right'].set_visible(False)
    ax.tick_params(axis='both', labelsize=12)  #设置刻度数字大小
    ax.tick_params(axis='x', width=1.5, length=3)
    ax.tick_params(axis='y', width=1.5, length=3)
# =========================================================================================
# ====================================== 6.执行部分=========================================
# =========================================================================================
if __name__ == "__main__":
    df = pd.read_excel( r'data.xlsx' )
    fig = plt.figure(figsize=(14, 12))  #创建图形
    # 定义网格布局
    gs = fig.add_gridspec(4,
                          3,
                          width_ratios=[1, 1, 0.6],
                          wspace=0.3,
                          hspace=0.4)
    #进行循环绘图
    for idx, (abs_key, trend_key, label_L, label_M) in enumerate(rows_config):  #遍历每一行的配置
        # --- 左列 (绝对值) ---
        ax_left = fig.add_subplot(gs[idx, 0])  # 在网格第一列添加子图
        df_abs = df[df['Metric'] == abs_key]  # 筛选绝对值指标的数据
        plot_ridge_column_from_data(ax_left, df_abs, FIGURE_CONFIG[abs_key])  # 调用函数绘制山脊图
        # 添加左上角编号标签
        ax_left.text(-0.1,
                     1.05,
                     label_L,
                     transform=ax_left.transAxes,
                     fontsize=14,
                     fontweight='normal')
        # --- 中列 (趋势值) ---
        ax_mid = fig.add_subplot(gs[idx, 1])  # 在网格第二列添加子图
        df_trend =df[df['Metric'] == trend_key]  # 筛选趋势指标的数据
        plot_ridge_column_from_data(ax_mid, df_trend, FIGURE_CONFIG[trend_key], is_trend=True)  # 调用函数绘制山脊图
        ax_mid.text(-0.1,
                    1.05,
                    label_M,
                    transform=ax_mid.transAxes,
                    fontsize=14,
                    fontweight='normal')
        # --- 右列 (散点图) ---
        ax_right = fig.add_subplot(gs[idx, 2])  # 在网格第三列添加子图
        plot_scatter_column_from_data(ax_right, df_trend, trend_key)  # 调用函数绘制散点图
    #保存
    plt.savefig(fr'Figure_{SELECTED_SCHEME_ID}.png', dpi=300, bbox_inches='tight')
    plt.savefig(fr'Figure_{SELECTED_SCHEME_ID}.pdf', bbox_inches='tight')

