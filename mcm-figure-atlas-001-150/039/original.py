# =========================================================================================
# ====================================== 1. 环境设置 =======================================
# =========================================================================================
import matplotlib.pyplot as plt
import mpltern
import numpy as np
import pandas as pd
import os
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.rcParams['font.size'] = 14
plt.rcParams['axes.linewidth'] = 1.0
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
# plt.rcParams['font.weight'] = 'bold'
# plt.rcParams['axes.labelweight'] = 'bold'
# =========================================================================================
# ======================================2.颜色库=======================================
# =========================================================================================
COLOR_SCHEMES = {
    1: 'plasma',
    2: 'viridis',
    3: 'inferno',
    4: 'magma',
    5: 'cividis',
    6: 'Greys',
    7: 'Purples',
    8: 'Blues',
    9: 'Greens',
    10: 'Oranges',
    11: 'Reds',
    12: 'YlOrBr',
    13: 'YlOrRd',
    14: 'OrRd',
    15: 'PuRd',
    16: 'RdPu',
    17: 'BuPu',
    18: 'GnBu',
    19: 'PuBu',
    20: 'YlGnBu',
    21: 'PuBuGn',
    22: 'BuGn',
    23: 'YlGn',
    24: 'PiYG',
    25: 'PRGn',
    26: 'BrBG',
    27: 'PuOr',
    28: 'RdGy',
    29: 'RdBu',
    30: 'RdYlBu',
    31: 'RdYlGn',
    32: 'Spectral',
    33: 'coolwarm',
    34: 'bwr',
    35: 'seismic',
    36: 'twilight',
    37: 'hsv',
    38: 'ocean',
    39: 'gist_earth',
    40: 'terrain'
}
scheme_id =1
current_cmap = COLOR_SCHEMES.get(scheme_id, 'plasma') #获取颜色方案
# =========================================================================================
# ======================================3.三元相图绘制函数======================================
# =========================================================================================
def draw_ternary_plot(df):
    #提取数据
    graminoid = df['Graminoid'].values # 右轴数据
    forb = df['Forb'].values # 左轴数据
    shrub = df['Shrub'].values # 下轴数据
    richness = df['Richness'].values # 用于颜色映射
    # 计算平均值
    mean_g = np.mean(graminoid)
    mean_f = np.mean(forb)
    mean_s = np.mean(shrub)
    # 创建画布
    fig = plt.figure(figsize=(10, 8.5))
    ax = fig.add_subplot(projection='ternary') #添加一个子图
    # 设置图框粗细
    for spine in ax.spines.values():
        spine.set_linewidth(2.0)
    # 在三元轴上绘制散点
    sc = ax.scatter(graminoid, # 第一个坐标轴数据
                    forb, # 第二个坐标轴数据
                    shrub, # 第三个坐标轴数据
                    c=richness, # 散点的颜色
                    cmap=current_cmap, # 使用的颜色映射表
                    s=45, #散点的大小
                    alpha=0.75, #散点的透明度
                    edgecolors='none', # 散点没有边缘轮廓线
                    vmin=5, # 颜色映射的最小值
                    vmax=20) # 颜色映射的最大值
    # 绘制三元图内的平均值中心点
    ax.scatter(mean_g, #第一个坐标
               mean_f, # 第二个坐标
               mean_s, # 第三个坐标
               c='black', #点颜色
               s=250, # 点大小
               zorder=10)
    # 下轴均值
    ax.scatter(0, #右轴坐标
               100 - mean_s, # 左轴坐标
               mean_s, # 下轴坐标
               c='black', # 点颜色
               s=250, # 点大小
               zorder=10,
               clip_on=False) # 允许点绘制在坐标轴边界之外而不被裁剪
    # 右轴均值
    ax.scatter(mean_g, #右轴坐标
               0, # 左轴坐标
               100 - mean_g, # 下轴坐标
               c='black', # 点颜色
               s=250, # 设置点大小
               zorder=10,
               clip_on=False) # 允许点绘制在坐标轴边界之外而不被裁剪
    # 左轴均值
    ax.scatter(100 - mean_f, #右轴坐标
               mean_f, # 左轴坐标
               0,# 下轴坐标
               c='black', # 点颜色
               s=250, # 点大小
               zorder=10,
               clip_on=False) # 允许点绘制在坐标轴边界之外而不被裁剪
    ax.grid(True, # 开启网格线
            linestyle='--', # 网格线样式
            color='lightgray', # 网格线颜色
            alpha=0.6) # 网格线透明度

    # 设定位置
    t_locs = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    # 设定标签
    t_labels = ['0', '20', '40', '60', '80', '100']
    #设置轴标注
    ax.taxis.set_ticks(t_locs, labels=t_labels)
    l_locs = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    l_labels = ['0', '20', '40', '60', '80', '100']
    ax.laxis.set_ticks(l_locs, labels=l_labels)
    r_locs = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    r_labels = ['0', '20', '40', '60', '80', '100']
    ax.raxis.set_ticks(r_locs, labels=r_labels)


    # 设置刻度标签
    ax.tick_params(labelsize=18, #体大小
                   tick1On=True, # 开启主刻度标记
                   # tick2On=True,# 开启次刻度标记.
                   width=2.0,# 刻度线粗细
                   length=6) # 刻度线长度

    # 清空轴的默认标签
    ax.set_tlabel('')
    ax.set_llabel('')
    ax.set_rlabel('')
    # 添加左轴的标题
    fig.text(0.24, # X坐标
             0.55, # Y坐标
             'Forb cover\n(%)', # 文本内容
             weight='bold',
             ha='right', # 水平对齐
             va='center', # 垂直对齐
             fontsize=18) # 字体大小
    # 添加右轴的标题
    fig.text(0.78, # X坐标
             0.55, # Y坐标
             'Graminoid\ncover (%)', # 文本内容
             weight='bold',
             ha='left', # 水平对齐
             va='center', # 垂直对齐
             fontsize=18) # 字体大小
    # 添加底轴的标题
    fig.text(0.51, # X坐标
             0.08, # Y坐标
             'Shrub cover (%)', # 文本内容
             weight='bold',
             ha='center', # 水平对齐
             va='top', # 垂直对齐
             fontsize=18) # 字体大小
    # 创建一个新的坐标轴
    cax = fig.add_axes([0.15, # 左边距
                        0.75, # 下边距
                        0.025, # 宽度
                        0.12]) # 高度
    # 创建颜色条
    cbar = plt.colorbar(sc, # 基于散点图创建颜色条
                        cax=cax, # 绘制在刚才创建的坐标轴上
                        orientation='vertical') # 设置方向为垂直
    # 设置颜色条坐标轴的标题
    cax.set_title('Plot richness', #内容
                  fontsize=16, # 字体大小
                  weight='bold',
                  pad=8, # 与颜色条的间距
                  loc='left') # 位置

    cbar.set_ticks([5, 10, 15, 20]) # 设置颜色条的具体刻度值
    cbar.ax.tick_params(labelsize=14, size=0) # 设置颜色条刻度标签
    cbar.outline.set_visible(False) # 隐藏颜色条的外边框
    # 调整子图布局
    plt.subplots_adjust(left=0.15, # 左侧
                        right=0.85, # 右侧
                        top=0.9, # 顶部
                        bottom=0.15) # 底部
    # 保存
    plt.savefig(fr'ternary_plot_scheme_{scheme_id}.png', dpi=300, bbox_inches='tight')
    plt.savefig(fr'ternary_plot_scheme_{scheme_id}.pdf', bbox_inches='tight')
    plt.close(fig)
# =========================================================================================
# ======================================4.执行部分======================================
# =========================================================================================
if __name__ == "__main__":
    excel_file_path = r'data.xlsx' # 数据路径
    df = pd.read_excel(excel_file_path )  # 读取数据
    draw_ternary_plot(df) # 调用绘图函数