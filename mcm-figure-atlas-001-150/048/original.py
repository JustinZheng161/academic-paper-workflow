# =========================================================================================
# ====================================== 1. 环境设置 =======================================
# =========================================================================================
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Circle, Rectangle, ConnectionPatch
from matplotlib.colors import LinearSegmentedColormap, Normalize
from scipy.spatial.distance import pdist, squareform
from scipy.stats import pearsonr
from sklearn.preprocessing import StandardScaler
import os
from skbio.stats.distance import mantel
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 12
import matplotlib
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
# =========================================================================================
# ======================================2.颜色库=======================================
# =========================================================================================
COLOR_SCHEMES = {
    1: {'cmap': ["#66C2A5", "white", "#FC8D62"],
        'p_colors': {'high': '#D73027', 'med': '#FC8D59', 'low': '#FEE090', 'none': '#E0E0E0'},
        'node': 'dimgray',
        'text': 'black'},
    2: {'cmap': ["#4575b4", "#ffffbf", "#d73027"],
        'p_colors': {'high': '#d73027', 'med': '#fc8d59', 'low': '#91bfdb', 'none': '#e0e0e0'}, 'node': '#404040',
        'text': 'black'},
    3: {'cmap': ["#762a83", "#f7f7f7", "#1b7837"],
        'p_colors': {'high': '#762a83', 'med': '#9970ab', 'low': '#a6dba0', 'none': '#d9d9d9'}, 'node': '#1b7837',
        'text': '#2c3e50'},
    4: {'cmap': ["#e66101", "#f7f7f7", "#5e3c99"],
        'p_colors': {'high': '#e66101', 'med': '#fdb863', 'low': '#b2abd2', 'none': '#e0e0e0'}, 'node': '#5e3c99',
        'text': 'black'},
    5: {'cmap': ["#404040", "#ffffff", "#ca0020"],
        'p_colors': {'high': '#ca0020', 'med': '#f4a582', 'low': '#bababa', 'none': '#eeeeee'}, 'node': '#404040',
        'text': 'black'},
    6: {'cmap': ["#a6611a", "#f5f5f5", "#018571"],
        'p_colors': {'high': '#a6611a', 'med': '#dfc27d', 'low': '#80cdc1', 'none': '#dadada'}, 'node': '#018571',
        'text': 'black'},
    7: {'cmap': ["#3b4cc0", "white", "#b40426"],
        'p_colors': {'high': '#b40426', 'med': '#f05b43', 'low': '#708cf1', 'none': '#dddddd'}, 'node': '#3b4cc0',
        'text': 'black'},
    8: {'cmap': ["#c51b7d", "#fde0ef", "#4d9221"],
        'p_colors': {'high': '#c51b7d', 'med': '#e9a3c9', 'low': '#a1d76a', 'none': '#e0e0e0'}, 'node': '#4d9221',
        'text': '#1a1a1a'},
    9: {'cmap': ["#8c510a", "#f6e8c3", "#01665e"],
         'p_colors': {'high': '#8c510a', 'med': '#bf812d', 'low': '#35978f', 'none': '#dcdcdc'}, 'node': '#543005',
         'text': '#3c2415'},
    10: {'cmap': ["#313695", "#ffffbf", "#a50026"],
         'p_colors': {'high': '#a50026', 'med': '#f46d43', 'low': '#74add1', 'none': '#e0e0e0'}, 'node': '#313695',
         'text': 'black'},
    11: {'cmap': ["#8dd3c7", "#ffffff", "#fb8072"],
         'p_colors': {'high': "#fb8072", 'med': "#fdb462", 'low': "#8dd3c7", 'none': "#f0f0f0"}, 'node': '#80b1d3',
         'text': '#555555'},
    12: {'cmap': ["#006837", "#ffffff", "#a50026"],
         'p_colors': {'high': '#a50026', 'med': '#d73027', 'low': '#1a9850', 'none': '#d9d9d9'}, 'node': 'black',
         'text': 'black'},
    13: {'cmap': ["#003f5c", "#ffffff", "#ffa600"],
         'p_colors': {'high': '#ffa600', 'med': '#ff6361', 'low': '#bc5090', 'none': '#eaeaea'}, 'node': '#003f5c',
         'text': '#2d2d2d'},
    14: {'cmap': ["#440154", "#ffffff", "#fde725"],
         'p_colors': {'high': '#440154', 'med': '#31688e', 'low': '#35b779', 'none': '#ecf0f1'}, 'node': '#440154',
         'text': 'black'},
    15: {'cmap': ["#2d004b", "#ffffff", "#b35806"],
         'p_colors': {'high': '#b35806', 'med': '#e08214', 'low': '#fdb863', 'none': '#e6e6e6'}, 'node': '#542788',
         'text': 'black'},
    16: {'cmap': ["#2b83ba", "#ffffff", "#d7191c"],
         'p_colors': {'high': '#d7191c', 'med': '#fdae61', 'low': '#abdda4', 'none': '#eaebed'}, 'node': '#2b83ba',
         'text': '#555555'},
    17: {'cmap': ["#5e4fa2", "#ffffff", "#9e0142"],
         'p_colors': {'high': '#9e0142', 'med': '#f46d43', 'low': '#66c2a5', 'none': '#e6e6e6'}, 'node': '#5e4fa2',
         'text': 'black'},
    18: {'cmap': ["#6a0dad", "#fff0f5", "#ff8c00"],
         'p_colors': {'high': '#ff4500', 'med': '#ff8c00', 'low': '#9370db', 'none': '#eeeeee'}, 'node': '#4b0082',
         'text': '#222222'},
    19: {'cmap': ["#5d4037", "#fff8e1", "#d84315"],
         'p_colors': {'high': '#d84315', 'med': '#ff7043', 'low': '#a1887f', 'none': '#efebe9'}, 'node': '#3e2723',
         'text': '#3e2723'},
    20: {'cmap': ["#89cff0", "#ffffff", "#f4c2c2"],
         'p_colors': {'high': '#ffb7b2', 'med': '#ffdac1', 'low': '#e2f0cb', 'none': '#f9f9f9'}, 'node': '#9faeab',
         'text': '#555555'},
    21: {'cmap': ["#7b2cbf", "#ffffff", "#ffc300"],
         'p_colors': {'high': '#ffc300', 'med': '#ff9e00', 'low': '#9d4edd', 'none': '#f3f3f3'}, 'node': '#3c096c',
         'text': '#240046'},
    22: {'cmap': ["#543005", "#f5f5f5", "#003c30"],
         'p_colors': {'high': '#8c510a', 'med': '#bf812d', 'low': '#35978f', 'none': '#e0e0e0'}, 'node': '#35978f',
         'text': '#333333'},
    23: {'cmap': ["#2c7bb6", "#ffffbf", "#d7191c"],
         'p_colors': {'high': '#d7191c', 'med': '#fdae61', 'low': '#abd9e9', 'none': '#e6e6e6'}, 'node': '#2c7bb6',
         'text': '#2b2b2b'},
    24: {'cmap': ["#607d8b", "#ffffff", "#ff5722"],
         'p_colors': {'high': '#ff5722', 'med': '#ff8a65', 'low': '#90a4ae', 'none': '#eceff1'}, 'node': '#455a64',
         'text': '#263238'},
    25: {'cmap': ["#000000", "#ffffff", "#ffeb3b"],
         'p_colors': {'high': '#fbc02d', 'med': '#fff176', 'low': '#757575', 'none': '#eeeeee'}, 'node': '#212121',
         'text': 'black'},
    26: {'cmap': ["#d81b60", "#fff0f5", "#f8bbd0"],
         'p_colors': {'high': '#ec407a', 'med': '#f48fb1', 'low': '#f06292', 'none': '#fce4ec'}, 'node': '#880e4f',
         'text': '#4a4a4a'},
    27: {'cmap': ["#1a237e", "#ffffff", "#ffd700"],
         'p_colors': {'high': '#ff8f00', 'med': '#ffca28', 'low': '#3949ab', 'none': '#e8eaf6'}, 'node': '#1a237e',
         'text': '#0d47a1'},
    28: {'cmap': ["#303f9f", "#ffffff", "#c2185b"],
         'p_colors': {'high': '#ad1457', 'med': '#ec407a', 'low': '#5c6bc0', 'none': '#eeeeee'}, 'node': '#283593',
         'text': 'black'},
    29: {'cmap': ["#6667AB", "#F5F5F9", "#FF6B6B"],
         'p_colors': {'high': '#FF6B6B', 'med': '#FF9E9E', 'low': '#6667AB', 'none': '#E6E6E6'}, 'node': '#6667AB',
         'text': '#4a4a4a'},
    30: {'cmap': ["#008080", "#FFFAFA", "#FA8072"],
         'p_colors': {'high': '#FA8072', 'med': '#FFA07A', 'low': '#20B2AA', 'none': '#F0F8FF'}, 'node': '#006666',
         'text': '#2F4F4F'},
    31: {'cmap': ["#CC7722", "#F4F4F0", "#2F4F4F"],
         'p_colors': {'high': '#CC7722', 'med': '#DEB887', 'low': '#708090', 'none': '#E5E5E5'}, 'node': '#8B4500',
         'text': '#2F4F4F'},
    32: {'cmap': ["#FFA500", "#FFFFFF", "#32CD32"],
         'p_colors': {'high': '#FF4500', 'med': '#FFA500', 'low': '#32CD32', 'none': '#F0FFF0'}, 'node': '#FF8C00',
         'text': '#333333'},
    33: {'cmap': ["#4B0082", "#FFFAF0", "#D4AF37"],
         'p_colors': {'high': '#D4AF37', 'med': '#F0E68C', 'low': '#9370DB', 'none': '#E6E6FA'}, 'node': '#4B0082',
         'text': '#2E2E2E'},
    34: {'cmap': ["#000000", "#FFFFFF", "#FF0000"],
         'p_colors': {'high': '#FF0000', 'med': '#FF6666', 'low': '#808080', 'none': '#D3D3D3'}, 'node': '#000000',
         'text': '#000000'},
    35: {'cmap': ["#006400", "#F0FFF0", "#FF1493"],
         'p_colors': {'high': '#FF1493', 'med': '#FF69B4', 'low': '#32CD32', 'none': '#E0FFE0'}, 'node': '#004d00',
         'text': '#1a1a1a'},
    36: {'cmap': ["#8D99AE", "#FFFFFF", "#EF233C"],
         'p_colors': {'high': '#D90429', 'med': '#EF233C', 'low': '#8D99AE', 'none': '#EDF2F4'}, 'node': '#2B2D42',
         'text': '#2B2D42'},
    37: {'cmap': ["#333333", "#D3D3D3", "#FFD700"],
         'p_colors': {'high': '#FFD700', 'med': '#F0E68C', 'low': '#808080', 'none': '#E0E0E0'}, 'node': '#333333',
         'text': '#000000'},
    38: {'cmap': ["#556B2F", "#FFFFF0", "#8B4513"],
         'p_colors': {'high': '#8B4513', 'med': '#CD853F', 'low': '#6B8E23', 'none': '#F5F5DC'}, 'node': '#556B2F',
         'text': '#333333'},
    39: {'cmap': ["#FF69B4", "#FFF5EE", "#FF6347"],
         'p_colors': {'high': '#FF6347', 'med': '#FFA07A', 'low': '#FFB6C1', 'none': '#FFF0F5'}, 'node': '#FF1493',
         'text': '#4a4a4a'},
    40: {'cmap': ["#008B8B", "#F5F5F5", "#FF8C00"],
         'p_colors': {'high': '#FF8C00', 'med': '#FFB07A', 'low': '#66CDAA', 'none': '#E0E0E0'}, 'node': '#2F4F4F',
         'text': '#2F4F4F'},
}
SCHEME_ID = 1  # 设置当前选用的配色方案
config = COLOR_SCHEMES.get(SCHEME_ID, COLOR_SCHEMES[1])  # 获取配色方案
cmap = LinearSegmentedColormap.from_list("custom_cmap", config['cmap'])  # 根据配置创建自定义的线性渐变色图
norm = Normalize(vmin=-1, vmax=1)  # 创建归一化对象，将数值映射到 [-1, 1] 范围
# =========================================================================================
# ======================================3.网络线颜色配置函数=======================================
# =========================================================================================
def get_mantel_color(p, p_colors):
    #根据 Mantel 检验的 p 值返回对应的颜色
    if p <= 0.001:
        return p_colors['high']
    if p <= 0.01:
        return p_colors['med']
    if p <= 0.05:
        return p_colors['low']
    return p_colors['none']
# =========================================================================================
# ======================================4.网络线粗细配置函数=======================================
# =========================================================================================
def get_dynamic_width(r, r_min, r_max):
    #根据相关系数 r 值动态计算线条宽度
    if r_max <= r_min:  # 最大最小值相等
        return 2.0  # 返回默认宽度
    val = abs(r)  # r的绝对值
    val = max(r_min, min(val, r_max))  # 限制在最大值、最小值之间
    normalized = (val - r_min) / (r_max - r_min)  # 对数值进行归一化处理
    return 0.5 + normalized * 5.0  # 将归一化值映射到0.5-5.5的宽度范围
# =========================================================================================
# ======================================5.显著性标记配置函数=======================================
# =========================================================================================
def get_sig_label(p):
    if p <= 0.001:
        return '***'
    if p <= 0.01:
        return '**'
    if p <= 0.05:
        return '*'
    return ''
# =========================================================================================
# ======================================6.绘图函数=======================================
# =========================================================================================
def plot_mantel_heatmap(variables, scales, corr_r, corr_p, mantel_df):
    text_color = config['text']  # 文本颜色
    node_color = config['node']  #节点颜色
    p_colors = config['p_colors']  #线颜色

    n_vars = len(variables)  # 右侧热图变量的数量
    n_scales = len(scales)  # 左侧节点的数量
    # 创建画布
    fig, ax = plt.subplots(figsize=(18, 14))
    ax.set_aspect('equal')  # 坐标轴比例
    ax.axis('off')  # 关闭坐标轴显示

    gap_size = 1.5  #、热图和右侧节点之间的间隔
    base_radius = 0.42  # 设置热图中圆点的基础半径系数
    anchor_coords = {}  # 初始化字典，用于存储左侧变量的连接锚点坐标
    for i in range(n_vars):  # 遍历行变量
        for j in range(n_vars):  # 遍历列变量
            if j >= i:  # 仅绘制对角线及右上方的三角区域

                grid_x = j  # 网格 x 坐标
                grid_y = (n_vars - 1) - i  # 网格 y 坐标
                # 创建矩形边框
                rect = Rectangle((grid_x - 0.5, grid_y - 0.5),  #坐标
                                 1,  # 宽度
                                 1,  # 高度
                                 fill=False,  # 不填充
                                 edgecolor='#E0E0E0',  # 边框颜色
                                 lw=1,  # 线宽
                                 zorder=1)  # 图层顺序

                ax.add_patch(rect)  # 将网格添加到坐标轴

                r_val = corr_r[i, j]  # 获取对应的相关系数 r 值
                p_val = corr_p[i, j]  # 获取对应的 p 值
                # 根据r值大小计算圆的半径，设定最小半径
                circle_radius = max(base_radius * abs(r_val), 0.05)
                # 创建圆形
                circle = Circle((grid_x, grid_y),  # 坐标
                                circle_radius,  # 半径
                                facecolor=cmap(norm(r_val)),  # 填充颜色
                                edgecolor=text_color,  # 边缘颜色
                                linewidth=0.5,  # 边缘线宽
                                zorder=2,  # 图层顺序
                                alpha=1)  # 透明度
                ax.add_patch(circle)  # 将圆形添加到坐标轴
                # 获取显著性星号标签
                sig_text = get_sig_label(p_val)

                if sig_text:  # 如果有显著性标记
                    star_color = 'white' if abs(r_val) > 0.4 else text_color  # 根据背景深浅自动调整星号颜色
                    #添加标记
                    ax.text(grid_x,  #x
                            grid_y - 0.1,  #y
                            sig_text,  # 文本内容
                            ha='center',  # 水平居中
                            va='center',  # 垂直居中
                            color=star_color,  # 文本颜色
                            fontsize=9,  # 字体大小
                            fontweight='bold',  # 字体加粗
                            zorder=3)  # 图层顺序

                if i == j:  #处理对角线
                    anchor_x = grid_x - 0.5 - gap_size  # 连接线锚点的 x 坐标
                    anchor_y = grid_y - 0.5  # 连接线锚点的 y 坐标
                    # 绘制锚点
                    ax.scatter(anchor_x,  #x
                               anchor_y,#y
                               s=50,  # 点的大小
                               c='gray',  # 颜色
                               edgecolors='none',  # 无边框
                               zorder=5)  # 图层顺序
                    anchor_coords[variables[i]] = (anchor_x, anchor_y)  # 存储该变量的锚点坐标
                    # 变量标签的 x 坐标
                    label_x = (anchor_x + (grid_x - 0.5)) / 2
                    # 绘制变量标签文本
                    ax.text(label_x, #x
                            anchor_y,#y
                            variables[i],  # 变量名称
                            ha='center',  # 水平居中
                            va='center',  # 垂直居中
                            fontsize=11,  # 字体大小
                            fontweight='bold',  # 字体加粗
                            color=text_color,  # 文本颜色
                            zorder=6)  # 图层顺序

    tick_len = 0.1  # 刻度线长度
    # 遍历变量以绘制顶部刻度线及标注
    for j, var in enumerate(variables):
        x = j  # x坐标
        top_y = n_vars - 1 + 0.5  # y 坐标
        # 绘制刻度线
        ax.plot([x, x],  # x坐标
                [top_y, top_y + tick_len],# y 坐标
                color=text_color,  # 颜色
                lw=0.8)  # 线宽
        # 绘制顶部变量标签
        ax.text(x,  # x坐标
                top_y + tick_len + 0.1,  # y 坐标
                var,  # 文本内容
                ha='left',  # 水平左对齐
                va='bottom',  # 垂直底部对齐
                rotation=45,  # 旋转
                fontsize=12,  # 字体大小
                fontweight='bold',  # 字体加粗
                color=text_color)  # 文本颜色

    # 遍历变量以绘制右侧刻度线及标注
    for i, var in enumerate(variables):
        y = (n_vars - 1) - i  # y 坐标
        right_x = (n_vars - 1) + 0.5  #x 坐标
        # 绘制刻度线
        ax.plot([right_x, right_x + tick_len],   # x坐标
                [y, y], # y 坐标
                color=text_color,  # 颜色
                lw=0.8)  # 线宽
        # 绘制变量标签
        ax.text(right_x + tick_len + 0.1,   # x坐标
                y,  # y 坐标
                var,  # 文本内容
                ha='left',  # 水平左对齐
                va='center',  # 垂直居中
                fontsize=12,  # 字体大小
                fontweight='bold',  # 字体加粗
                color=text_color)  # 文本颜色

    scale_coords = {}  # 初始化字典，存储左侧节点的坐标
    # 在垂直方向上均匀分布尺度节点的位置
    scale_y_positions = np.linspace(n_vars -8, 1, n_scales)
    # 倒序遍历左侧节点名称
    for idx, name in enumerate(reversed(scales)):
        sy = scale_y_positions[idx]  # y 坐标
        sx =3-sy  # x 坐标
        real_scale_idx = n_scales - 1 - idx  # 计算原始索引
        scale_coords[real_scale_idx] = (sx, sy)  # 存储尺度节点坐标
        # 绘制节点
        ax.scatter(sx, # x 坐标
                   sy, # y 坐标
                   s=200,  # 节点大小
                   c=node_color,  # 节点颜色
                   edgecolors='none',  # 无边框
                   zorder=10)  # 图层顺序
        # 绘制文本
        ax.text(sx - 0.4, # x 坐标
                sy, # y 坐标
                name,  # 文本内容
                ha='right',  # 水平右对齐
                va='center',  # 垂直居中
                fontsize=13,  # 字体大小
                fontweight='bold',  # 字体加粗
                color=text_color)  # 文本颜色

    r_abs_min = mantel_df['r'].abs().min()  # Mantel r 值的绝对值最小值
    r_abs_max = mantel_df['r'].abs().max()  # Mantel r 值的绝对值最大值
    # 如果最大最小值相等
    if r_abs_min == r_abs_max: r_abs_min = 0
    # 创建变量名到索引的映射字典
    var_to_idx = {v: k for k, v in enumerate(variables)}

    for scale_idx in range(n_scales):  # 遍历
        # 获取当前的所有 Mantel 结果行
        rows = mantel_df[mantel_df['scale_index'] == scale_idx]

        rows = rows.copy()  # 创建副本
        rows['var_idx'] = rows['var'].map(var_to_idx)  # 映射变量索引
        rows = rows.sort_values(by='var_idx')  # 按变量索引排序

        # 定义弯曲阈值和弧度
        curve_count_threshold = 9  # 阈值
        arc_radius = 0.1  # 弯曲弧度大小

        for _, row in rows.iterrows():  # 遍历每一行结果
            var_name = row['var']  # 获取变量名
            var_idx = row['var_idx']  # 获取变量的索引位置 (相当于你代码中的 i)

            color = get_mantel_color(row['p'], p_colors)  # 根据 p 值获取线条颜色
            lw = get_dynamic_width(row['r'], r_abs_min, r_abs_max)  # 根据 r 值计算线条宽度

            # 决定了向上还是向下弯曲
            if var_idx > curve_count_threshold:
                current_rad = -arc_radius  # 向上/向内
            else:
                current_rad = arc_radius  # 向下/向外

            # 创建连接线
            con = ConnectionPatch(
                xyA=scale_coords[scale_idx],  # 起点坐标
                xyB=anchor_coords[var_name],  # 终点坐标
                coordsA="data",  # 坐标系类型
                coordsB="data",
                axesA=ax,  # 所属坐标轴
                axesB=ax,
                arrowstyle="-",  # 箭头样式
                connectionstyle=f"arc3,rad={current_rad}",
                color=color,  # 线条颜色
                linewidth=lw,  # 线条宽度
                alpha=0.8,  # 透明度
                zorder=4  # 图层顺序
            )
            ax.add_patch(con)  # 添加连接线到坐标轴

    legend_left = n_vars + 3  # 设置图例左边缘的 x 坐标
    # 添加颜色条的子坐标轴
    cax = fig.add_axes([0.82,   # 左
                        0.60,# 下
                        0.011,# 宽
                        0.15])# 高
    # 创建颜色条
    cb = plt.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cmap),cax=cax)
    # 颜色条标题
    cb.set_label("Pearson's r",fontsize=12,labelpad=10,color=text_color)
    # 设置颜色条刻度参数
    cb.ax.yaxis.set_tick_params(color=text_color, labelcolor=text_color)
    cb.outline.set_edgecolor(text_color)  # 颜色条边框颜色

    p_legend_y = n_vars - 7  # Mantel p 值图例的起始 y 坐标
    # 标题
    ax.text(legend_left-1.5,  #x
            p_legend_y,#y
            "Mantel's p",#文本
            fontsize=12,#大小
            fontweight='bold',#粗细
            color=text_color)#颜色
    p_legend_y -= 0.4  # 向下移动坐标
    # 遍历 p 值图例项
    for label, color in [('p <= 0.001', p_colors['high']),
                         ('0.001 < p <= 0.01', p_colors['med']),
                         ('0.01 < p <= 0.05', p_colors['low']),
                         ('p > 0.05', p_colors['none'])]:
        # 网络线颜色图例圆点
        ax.scatter(legend_left-1.5,  #x
                   p_legend_y,#y
                   s=120,#大小
                   c=color,#颜色
                   edgecolors='none')#不要边缘线
        # 绘制图例文字
        ax.text(legend_left -1, #x
                p_legend_y,#y
                label.replace('<=', r'$\leq$').replace('<', '$<$'),  #文本
                va='center',  # 垂直居中
                fontsize=11,#大小
                color=text_color)#颜色
        p_legend_y -= 0.9  # 向下移动坐标以便绘制下一项
    r_legend_y = p_legend_y - 0.5  # Mantel r 值图例的起始 y 坐标
    # 绘制标题
    ax.text(legend_left-1.5,  #x
            r_legend_y,#y
            "Mantel's r",#文本
            fontsize=12,#大小
            fontweight='bold',#粗细
            color=text_color)#颜色
    r_legend_y -= 0.8  # 向下移动坐标
    # 生成图例用的 r 值序列
    legend_r_values = np.linspace(r_abs_min, r_abs_max, 5) if r_abs_max > r_abs_min else [r_abs_max]
    for r_val in legend_r_values:  # 遍历 r 值
        lw = get_dynamic_width(r_val, r_abs_min, r_abs_max)  # 计算对应的线宽
        # 绘制图例线条
        ax.plot([legend_left-1.5, legend_left ],  #起
                [r_legend_y, r_legend_y],#终
                color=text_color,#颜色
                lw=lw)#粗细
        # 绘制文本
        ax.text(legend_left +0.15,  #x
                r_legend_y,#y
                "{:.2f}".format(r_val),  # 文本
                va='center',  # 垂直居中
                fontsize=11,#大小
                color=text_color)#颜色
        r_legend_y -= 0.8  # 向下移动坐标

    #保存
    plt.savefig( fr'theme{SCHEME_ID }.png', dpi=300, bbox_inches='tight')
    plt.savefig( fr'theme{SCHEME_ID }.pdf', dpi=300, bbox_inches='tight')
# =========================================================================================
# ======================================7.主程序=======================================
# =========================================================================================
if __name__ == "__main__":
    target_file = r'mantel_raw_data.xlsx'  #输入数据
    var_slice_obj = slice(0, 18)    # 变量数据
    scale_slice_obj = slice(18, 22)  # 目标数据

    df = pd.read_excel(target_file, sheet_name=0)  # 读取
    df_vars = df.iloc[:, var_slice_obj]  # 获取变量数据
    df_scales = df.iloc[:, scale_slice_obj]  # 获取目标数据
    variables = df_vars.columns.tolist()  # 获取变量名称
    scales = df_scales.columns.tolist()  # 获取目标名称

    # 实例化标准化器
    scaler = StandardScaler()

    # 对变量数据标准化，并转回 DataFrame (保持列名和索引，方便后续 corr 计算)
    df_vars_std = pd.DataFrame(scaler.fit_transform(df_vars),
                               columns=df_vars.columns,
                               index=df_vars.index)

    # 对尺度数据标准化，并转回 DataFrame
    df_scales_std = pd.DataFrame(scaler.fit_transform(df_scales),
                                 columns=df_scales.columns,
                                 index=df_scales.index)

    left_data = df_vars_std.values  # 获取变量数据的 numpy 数组
    right_data = df_scales_std.values  # 获取目标数据的 numpy 数组

    n_left = left_data.shape[1]  # 获取右侧变量数量
    n_right = right_data.shape[1]  # 获取左侧目标数量

    mantel_r = np.zeros((n_left, n_right))  # 初始化存储 Mantel r 值的零矩阵
    mantel_p = np.zeros((n_left, n_right))  # 初始化存储 Mantel p 值的零矩阵

    for i in range(n_left):  # 遍历右侧每个变量
        for j in range(n_right):  # 遍历左侧每个目标
            var_left_col = left_data[:, i:i + 1]  # 提取左侧当前列数据
            var_right_col = right_data[:, j:j + 1]  # 提取右侧当前列数据
            # 计算右侧变量数据的距离矩阵
            dist_matrix_left = squareform(pdist(var_left_col, metric='euclidean'))#euclidean，braycurtis
            # 计算左侧变量数据距离矩阵
            dist_matrix_right = squareform(pdist(var_right_col, metric='euclidean'))
            r, p, _ = mantel(dist_matrix_left, dist_matrix_right, method='spearman', permutations=9999)  # 执行 Mantel 检验
            mantel_r[i, j] = r  # 存储 r 值
            mantel_p[i, j] = p  # 存储 p 值
    mantel_results_list = []  # 初始化结果列表
    for i in range(n_left):  # 遍历右侧索引
        for j in range(n_right):  # 遍历左侧索引
            mantel_results_list.append({
                'scale': scales[j],  # 目标名称
                'scale_index': j,  # 目标索引
                'var': variables[i],  # 变量名称
                'r': mantel_r[i, j],  # r 值
                'p': mantel_p[i, j]  # p 值
            })

    mantel_df = pd.DataFrame(mantel_results_list)  # 将结果列表转换为 DataFrame
    corr_matrix = df_vars.corr(method='pearson')  # 计算右侧变量间的皮尔逊相关系数矩阵
    corr_r = corr_matrix.values  # 获取相关系数数值矩阵
    corr_p_matrix = np.zeros((n_left, n_left))  # 初始化相关系数 p 值矩阵

    for i in range(n_left):  # 遍历行变量
        for j in range(n_left):  # 遍历列变量
            if i != j:  # 如果不是自身对比
                _, p_val = pearsonr(df_vars.iloc[:, i], df_vars.iloc[:, j])  # 计算两列间的皮尔逊相关性 p 值
                corr_p_matrix[i, j] = p_val  # 存储 p
    # 调用绘图函数
    plot_mantel_heatmap(variables,   #传入变量列表
                        scales,  # 传入目标列表
                        corr_r,  # 传入相关系数矩阵
                        corr_p_matrix,  # 传入相关性 p 值矩阵
                        mantel_df # 传入 Mantel 分析结果
                       )

    # 将分析结果保存为本地 Excel 文件
    output_excel_path = r'analysis_results.xlsx'
    # 换为 DataFrame
    df_corr_p = pd.DataFrame(corr_p_matrix, index=variables, columns=variables)
    with pd.ExcelWriter(output_excel_path, engine='openpyxl') as writer:
        # Mantel Test
        mantel_df.to_excel(writer, sheet_name='Mantel_Results', index=False)
        # 变量间相关系数
        corr_matrix.to_excel(writer, sheet_name='Pearson_R_Matrix')
        #变量间相关性显著性
        df_corr_p.to_excel(writer, sheet_name='Pearson_P_Matrix')
