# =========================================================================================
# ====================================== 1. 库的导入 =========================================
# =========================================================================================
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.colors as mcolors
import numpy as np
import pandas as pd
import os
import math
import matplotlib
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['axes.unicode_minus'] = False
# =========================================================================================
# ====================================== 2. 颜色库==========================
# =========================================================================================
COLOR_SCHEMES = {
    1: {
        'palette': ['#D32F2F', '#FF5722', '#FF9800', '#FDD835', '#CDDC39', '#4CAF50', '#009688', '#1976D2', '#673AB7', '#E91E63', '#795548', '#607D8B'],
        'cmap_colors': ["#F8BBD0", "#FFF176", "#66BB6A", "#1B5E20"]
    },
    2: {
        'palette': ['#0D47A1', '#1565C0', '#1976D2', '#1E88E5', '#42A5F5', '#64B5F6', '#90CAF9', '#BBDEFB', '#E3F2FD', '#00BCD4', '#0097A7', '#006064'],
        'cmap_colors': ["#E1F5FE", "#80DEEA", "#0091EA", "#000055"]
    },
    3: {
        'palette': ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf', '#393b79', '#637939'],
        'cmap_colors': ["#FFF9C4", "#FFB74D", "#D50000", "#3E0000"]
    },
    4: {
        'palette': ['#1B5E20', '#2E7D32', '#388E3C', '#43A047', '#4CAF50', '#66BB6A', '#81C784', '#A5D6A7', '#C8E6C9', '#827717', '#9E9D24', '#AFB42B'],
        'cmap_colors': ["#F1F8E9", "#AED581", "#558B2F", "#1B5E20"]
    },
    5: {
        'palette': ['#006064', '#00838F', '#0097A7', '#00ACC1', '#00BCD4', '#26C6DA', '#4DD0E1', '#80DEEA', '#B2EBF2', '#004D40', '#00695C', '#00897B'],
        'cmap_colors': ["#E0F7FA", "#4DD0E1", "#0277BD", "#000033"]
    },
    6: {
        'palette': ['#3E2723', '#4E342E', '#5D4037', '#795548', '#8D6E63', '#A1887F', '#BCAAA4', '#D7CCC8', '#BF360C', '#D84315', '#E64A19', '#F4511E'],
        'cmap_colors': ["#FFF3E0", "#FFB74D", "#D84315", "#3E2723"]
    },
    7: {
        'palette': ['#880E4F', '#AD1457', '#C2185B', '#D81B60', '#E91E63', '#EC407A', '#F06292', '#F48FB1', '#F8BBD0', '#4A148C', '#7B1FA2', '#9C27B0'],
        'cmap_colors': ["#FCE4EC", "#F06292", "#9C27B0", "#311B92"]
    },
    8: {
        'palette': ['#440154', '#482878', '#3E4A89', '#31688E', '#26828E', '#1F9E89', '#35B779', '#6DCD59', '#B4DE2C', '#FDE725', '#21918c', '#5ec962'],
        'cmap_colors': ["#440154", "#31688E", "#35B779", "#FDE725"]
    },
    9: {
        'palette': ['#D53E4F', '#F46D43', '#FDAE61', '#FEE08B', '#E6F598', '#ABDDA4', '#66C2A5', '#3288BD', '#5E4FA2', '#9E0142', '#D53E4F', '#F46D43'],
        'cmap_colors': ["#2B83BA", "#ABDDA4", "#FDAE61", "#D7191C"]
    },
    10: {
        'palette': ['#000004', '#1B0C41', '#4A0C6B', '#781C6D', '#A52C60', '#CF3759', '#ED6925', '#FB9A06', '#FCFDBF', '#51127c', '#b73779', '#fc8961'],
        'cmap_colors': ["#000004", "#721F81", "#F1605D", "#FCFDBF"]
    },
    11: {
        'palette': ['#000000', '#212121', '#424242', '#616161', '#757575', '#9E9E9E', '#BDBDBD', '#E0E0E0', '#F5F5F5', '#333333', '#666666', '#999999'],
        'cmap_colors': ["#F5F5F5", "#BDBDBD", "#616161", "#000000"]
    },
    12: {
        'palette': ['#7A7281', '#8B968D', '#A39391', '#B09F84', '#C7B8A1', '#D4C5B0', '#969CBA', '#85919D', '#6E7B8B', '#778899', '#BC8F8F', '#CD5C5C'],
        'cmap_colors': ["#F5F5F5", "#90A4AE", "#8D6E63", "#3E2723"]
    },
    13: {
        'palette': ['#FFADAD', '#FFD6A5', '#FDFFB6', '#CAFFBF', '#9BF6FF', '#A0C4FF', '#BDB2FF', '#FFC6FF', '#FFFFFC', '#FF9AA2', '#E2F0CB', '#B5EAD7'],
        'cmap_colors': ["#FFF9C4", "#FFEE58", "#FF4081", "#7B1FA2"]
    },
    14: {
        'palette': ['#800000', '#A52A2A', '#CC5500', '#DBA507', '#556B2F', '#2F4F4F', '#191970', '#483D8B', '#4B0082', '#8B4513', '#D2691E', '#CD853F'],
        'cmap_colors': ["#FFF9C4", "#26A69A", "#FF5722", "#1A237E"]
    },
    15: {
        'palette': ['#FF00FF', '#00FFFF', '#00FF00', '#FFFF00', '#FF0099', '#6E0DD0', '#00E5FF', '#AA00FF', '#E0E0E0', '#FF1493', '#00FF7F', '#1E90FF'],
        'cmap_colors': ["#121212", "#2979FF", "#D500F9", "#FFFF00"]
    },
    16: {
        'palette': ['#B71C1C', '#C62828', '#E53935', '#EF5350', '#FFCDD2', '#BBDEFB', '#42A5F5', '#1E88E5', '#1565C0', '#0D47A1', '#82B1FF', '#FF8A80'],
        'cmap_colors': ["#0D47A1", "#90CAF9", "#FFAB91", "#D50000"]
    },
    17: {
        'palette': ['#FF6D00', '#FF9100', '#FFAB40', '#FFD180', '#E0F7FA', '#80DEEA', '#26C6DA', '#00BCD4', '#0097A7', '#006064', '#E65100', '#F57C00'],
        'cmap_colors': ["#006064", "#B2DFDB", "#FFB74D", "#BF360C"]
    },
    18: {
        'palette': ['#D32F2F', '#FBC02D', '#388E3C', '#1976D2', '#7B1FA2', '#5D4037', '#616161', '#455A64', '#C2185B', '#512DA8', '#0097A7', '#0288D1'],
        'cmap_colors': ["#F1F8E9", "#66BB6A", "#FDD835", "#D32F2F"]
    },
    19: {
        'palette': ['#FF0000', '#FF7F00', '#FFFF00', '#00FF00', '#0000FF', '#4B0082', '#9400D3', '#FF1493', '#00CED1', '#ADFF2F', '#FF4500', '#2E8B57'],
        'cmap_colors': ["#2962FF", "#00C853", "#FFD600", "#D50000"]
    },
    20: {
        'palette': ['#0C2D48', '#145DA0', '#2E8BC0', '#B1D4E0', '#ECEFF1', '#F3E5AB', '#F1C40F', '#D4AF37', '#B8860B', '#2C3E50', '#34495E', '#95A5A6'],
        'cmap_colors': ["#F5F5F5", "#90A4AE", "#FFD54F", "#1A237E"]
    },
    21: {
        'palette': ['#3E2723', '#4E342E', '#5D4037', '#795548', '#8D6E63', '#A1887F', '#D7CCC8', '#EFEBE9', '#6D4C41', '#8D6E63', '#A1887F', '#BCAAA4'],
        'cmap_colors': ["#EFEBE9", "#BCAAA4", "#795548", "#3E2723"]
    },
    22: {
        'palette': ['#455A64', '#546E7A', '#607D8B', '#78909C', '#90A4AE', '#B0BEC5', '#CFD8DC', '#ECEFF1', '#37474F', '#263238', '#546E7A', '#78909C'],
        'cmap_colors': ["#ECEFF1", "#90A4AE", "#546E7A", "#263238"]
    },
    23: {
        'palette': ['#880E4F', '#AD1457', '#C2185B', '#D81B60', '#EC407A', '#F48FB1', '#F8BBD0', '#FCE4EC', '#F06292', '#E91E63', '#D81B60', '#C2185B'],
        'cmap_colors': ["#FCE4EC", "#F06292", "#C2185B", "#880E4F"]
    },
    24: {
        'palette': ['#33691E', '#558B2F', '#689F38', '#8BC34A', '#AED581', '#DCEDC8', '#F1F8E9', '#8D6E63', '#6D4C41', '#4E342E', '#9CCC65', '#7CB342'],
        'cmap_colors': ["#F1F8E9", "#AED581", "#558B2F", "#3E2723"]
    },
    25: {
        'palette': ['#1A237E', '#283593', '#303F9F', '#3949AB', '#5C6BC0', '#7986CB', '#9FA8DA', '#C5CAE9', '#E8EAF6', '#3D5AFE', '#304FFE', '#536DFE'],
        'cmap_colors': ["#E8EAF6", "#7986CB", "#303F9F", "#1A237E"]
    },
    26: {
        'palette': ['#00E676', '#1DE9B6', '#00B0FF', '#651FFF', '#3D5AFE', '#2979FF', '#00E5FF', '#18FFFF', '#B2FF59', '#76FF03', '#64DD17', '#00C853'],
        'cmap_colors': ["#000000", "#311B92", "#00B0FF", "#69F0AE"]
    },
    27: {
        'palette': ['#E65100', '#EF6C00', '#F57C00', '#FB8C00', '#FF9800', '#FFB74D', '#FFCC80', '#FFE0B2', '#FFF3E0', '#FF6F00', '#FF8F00', '#FFA000'],
        'cmap_colors': ["#FFF3E0", "#FFB74D", "#F57C00", "#BF360C"]
    },
    28: {
        'palette': ['#1B5E20', '#33691E', '#43A047', '#00695C', '#00897B', '#009688', '#26A69A', '#4DB6AC', '#B2DFDB', '#E0F2F1', '#2E7D32', '#388E3C'],
        'cmap_colors': ["#E0F2F1", "#4DB6AC", "#2E7D32", "#004D40"]
    },
    29: {
        'palette': ['#311B92', '#4527A0', '#512DA8', '#7B1FA2', '#C2185B', '#D84315', '#E64A19', '#F4511E', '#FF7043', '#FF8A65', '#9575CD', '#7E57C2'],
        'cmap_colors': ["#4527A0", "#AB47BC", "#FF7043", "#FFD54F"]
    },
    30: {
        'palette': ['#006064', '#00838F', '#0097A7', '#00BCD4', '#26C6DA', '#4DD0E1', '#80DEEA', '#B2EBF2', '#E0F7FA', '#00ACC1', '#00E5FF', '#18FFFF'],
        'cmap_colors': ["#E0F7FA", "#4DD0E1", "#00ACC1", "#006064"]
    },
    31: {
        'palette': ['#1A237E', '#0D47A1', '#0277BD', '#B71C1C', '#D32F2F', '#E57373', '#F9A825', '#FBC02D', '#FFF176', '#33691E', '#558B2F', '#8BC34A'],
        'cmap_colors': ["#FFFDE7", "#F06292", "#1976D2", "#0D47A1"]
    },
    32: {
        'palette': ['#000000', '#212121', '#3E2723', '#827717', '#9E9D24', '#AFB42B', '#C0CA33', '#D4E157', '#F0F4C3', '#FFD700', '#FFC107', '#FFB300'],
        'cmap_colors': ["#212121", "#4E342E", "#FFD700", "#FFF59D"]
    },
    33: {
        'palette': ['#D500F9', '#AA00FF', '#6200EA', '#2962FF', '#00B0FF', '#00E5FF', '#FFFF00', '#FFEA00', '#FFD600', '#FFC400', '#FFAB00', '#FF6D00'],
        'cmap_colors': ["#FFFF00", "#FF4081", "#2979FF", "#651FFF"]
    },
    34: {
        'palette': ['#3E2723', '#5D4037', '#795548', '#8D6E63', '#A1887F', '#BCAAA4', '#D7CCC8', '#FFECB3', '#FFF8E1', '#8B4513', '#A0522D', '#D2691E'],
        'cmap_colors': ["#FFF8E1", "#BCAAA4", "#795548", "#1B0000"]
    },
    35: {
        'palette': ['#0D47A1', '#1565C0', '#1976D2', '#1E88E5', '#42A5F5', '#90CAF9', '#BBDEFB', '#E3F2FD', '#F0F8FF', '#4682B4', '#5F9EA0', '#87CEEB'],
        'cmap_colors': ["#F0F8FF", "#90CAF9", "#1976D2", "#0D47A1"]
    },
    36: {
        'palette': ['#F50057', '#FF4081', '#F48FB1', '#651FFF', '#7C4DFF', '#B388FF', '#00E676', '#69F0AE', '#B9F6CA', '#FF1744', '#2979FF', '#00C853'],
        'cmap_colors': ["#121212", "#6200EA", "#C51162", "#00C853"]
    },
    37: {
        'palette': ['#004D40', '#00695C', '#00897B', '#A6BDDB', '#D0D1E6', '#FDAE6B', '#F16913', '#D94801', '#8C2D04', '#7F0000', '#E6550D', '#FD8D3C'],
        'cmap_colors': ["#D0D1E6", "#74A9CF", "#FDAE6B", "#8C2D04"]
    },
    38: {
        'palette': ['#212121', '#424242', '#616161', '#B71C1C', '#C62828', '#D32F2F', '#E53935', '#F44336', '#EF5350', '#757575', '#9E9E9E', '#BDBDBD'],
        'cmap_colors': ["#E0E0E0", "#9E9E9E", "#D32F2F", "#212121"]
    },
    39: {
        'palette': ['#B58900', '#CB4B16', '#DC322F', '#D33682', '#6C71C4', '#268BD2', '#2AA198', '#859900', '#93A1A1', '#586E75', '#657B83', '#839496'],
        'cmap_colors': ["#FDF6E3", "#EEE8D5", "#93A1A1", "#586E75"]
    },
    40: {
        'palette': ['#424242', '#616161', '#757575', '#9E9E9E', '#BDBDBD', '#FFEE58', '#FDD835', '#FBC02D', '#F9A825', '#F57F17', '#FFF176', '#FFEB3B'],
        'cmap_colors': ["#E0E0E0", "#9E9E9E", "#FFEE58", "#FBC02D"]
    }
}
SELECTED_SCHEME= 10  # 选择配色方案
CURRENT_SCHEME = COLOR_SCHEMES.get(SELECTED_SCHEME, COLOR_SCHEMES[1])  #获取当前选择的配色方案
PALETTE = CURRENT_SCHEME['palette']  #单因子颜色
CMAP_COLORS = CURRENT_SCHEME['cmap_colors']  #交互作用热力图渐变色
# =========================================================================================
# ====================================== 3. 绘图函数 =========================================
# =========================================================================================
def draw_geodetector_chart(wheat_matrix,#左上角热图数据
                           maize_matrix,#右下角数据
                           wheat_single,#内圈数据
                           maize_single,#外圈数据
                           labels,#特征
                           save_dir):#保存路径
    n_factors = len(labels)  #因子数量
    # 生成颜色映射字典
    factor_colors = {
        label: PALETTE[i % len(PALETTE)]  for i, label in enumerate(labels)
    }
    #根据标签顺序生成对应的颜色列表，用于饼图绘制
    color_list = [factor_colors[l] for l in labels]
    #基于当前方案的颜色点创建一个自定义的线性分段颜色映射
    custom_cmap = mcolors.LinearSegmentedColormap.from_list(f"custom_scheme_{SELECTED_SCHEME}", CMAP_COLORS, N=256)
    # vmin = min(np.nanmin(wheat_matrix), np.nanmin(maize_matrix))
    # vmax = max(np.nanmax(wheat_matrix), np.nanmax(maize_matrix))
    norm = mcolors.Normalize(vmin=0, vmax=1)  #创建颜色归一化对象
    # 创建画布
    fig = plt.figure(figsize=(16, 10), facecolor='white')
    # ------------------------------------------------------------------
    #左上角热图
    # -------------------------------------------------------------------
    # 在画布上添加一个新的坐标轴用于绘制交互作用热图，[左, 下, 宽, 高]
    ax_wheat = fig.add_axes([0.15, 0.45, 0.35, 0.5])
    ax_wheat.set_aspect('equal')  #设置坐标轴的纵横比为相等
    ax_wheat.axis('off')  #不显示边框和刻度
    ax_wheat.set_xlim(0, n_factors)  # x 轴范围
    ax_wheat.set_ylim(0, n_factors)  #y 轴范围
    for y in range(n_factors):  # 遍历行
        for x in range(n_factors):  # 遍历列
            if y >= x:
                val = wheat_matrix[y, x]  #获取对应位置的值
                if pd.isna(val): continue  # 如果值为空，跳过
                color = custom_cmap(norm(val))  #根据数值获取对应的颜色
                # 创建一个矩形块
                rect = patches.Rectangle((x + 0.02, y + 0.02),  #坐标
                                         0.96,  #宽度
                                         0.96,  #高度
                                         linewidth=0,  #边框线宽
                                         facecolor=color)  #填充颜色
                ax_wheat.add_patch(rect)  #将矩形块添加到坐标轴中
    #添加标签
    for x in range(n_factors):  # 遍历 x 轴方向的因子
        # 在顶部添加列标签
        ax_wheat.text(x + 0.5,  #x 坐标
                      n_factors + 0.2,  #y 坐标
                      labels[x],  #文本内容
                      ha='center',  #水平对齐
                      va='bottom',  #垂直对齐
                      fontsize=12)  #字体大小
    for y in range(n_factors):  # 遍历 y 轴方向的因子
        # 在左侧添加行标签
        ax_wheat.text(-0.2, #x 坐标
                      y + 0.5,#y 坐标
                      labels[y],#文本内容
                      ha='right',#水平对齐
                      va='center', #垂直对齐
                      fontsize=12)#字体大小

    #子标题位置
    ax_wheat.text(n_factors * 0.8,  #x 坐标
                  n_factors * 0.7,  #y 坐标
                  "Wheat",  #文本内容
                  fontsize=20,  #字体大小为
                  bbox=dict(  # 文本边框的样式
                      facecolor='white',  #填充背景色
                      edgecolor='gray',  #边框线的颜色
                      pad=6  #内边距
                  ))
    # -------------------------------------------------------------------
    # 右下角热图
    # -------------------------------------------------------------------
    # 添加坐标轴，[左, 下, 宽, 高]
    ax_maize = fig.add_axes([0.45, 0.05, 0.35, 0.5])
    ax_maize.set_aspect('equal')  #设置纵横比
    ax_maize.axis('off')  #关闭坐标轴
    ax_maize.set_xlim(0, n_factors)  #x轴范围
    ax_maize.set_ylim(0, n_factors)  #y轴范围
    for y in range(n_factors):  # 遍历行
        for x in range(n_factors):  # 遍历列
            if x >= y:
                val = maize_matrix[y, x]  #获取对应位置的值
                if pd.isna(val): continue  # 如果值为空，跳过
                color = custom_cmap(norm(val))  #获取颜色
                # 创建矩形块
                rect = patches.Rectangle((x + 0.02, y + 0.02),#坐标
                                         0.96,#宽
                                         0.96,#高
                                         linewidth=0,#边框线粗细
                                         facecolor=color)#颜色
                ax_maize.add_patch(rect)  #添加矩形块
    #添加标签
    for x in range(n_factors):  #x轴方向
        # 在底部添加列标签
        ax_maize.text(x + 0.5, -0.4,  #坐标
                      labels[x],  #内容
                      ha='center',  #水平对齐方式
                      va='top',  # 垂直对齐方式
                      fontsize=12)  #字体大小
    for y in range(n_factors):  #  y轴方向
        # 在右侧添加行标签
        ax_maize.text(n_factors + 0.2,#坐标
                      y + 0.5,#坐标
                      labels[y], #内容
                      ha='left', #水平对齐方式
                      va='center',# 垂直对齐方式
                      fontsize=12)#字体大小
    # 添加子图标题 (Maize)
    ax_maize.text(n_factors * 0.6,  # x 坐标
                  n_factors * 0.8,  #y 坐标
                  "Maize",  #文本内容
                  fontsize=20,  # 字体大小
                  bbox=dict(  # 设置文本背景框
                      facecolor='white',  #背景框填充色
                      edgecolor='gray',  #边框线颜色
                      pad=6  # 内边距
                  ))
    # 添加主标题
    ax_maize.text(n_factors * 0.5,  #x 坐标
                  n_factors * 1.3,  #y 坐标
                  "Double Factors\nInteraction",  #内容
                  fontsize=24,  #大小
                  color='#5C6BC0',  #字体颜色
                  ha='center',  #水平对齐方式
                  fontweight='bold')  #字体粗细
    # -------------------------------------------------------------------
    # 中间圆环图
    # -------------------------------------------------------------------
    # 添加中间圆环图的坐标轴
    ax_pie = fig.add_axes([0.33,  #左
                           0.35,  # 下边界
                           0.3,  #占画布总宽度
                           0.3])  # 占画布总高度
    ax_pie.set_aspect('equal')  # 设置纵横比
    ax_pie.set_xlim(-1.7, 1.7)  # x 轴范围
    ax_pie.set_ylim(-1.7, 1.7)  # y 轴范围
    ax_pie.axis('off')  #关闭坐标轴

    r_outer = 1.45  #外圆环半径
    w_outer = 0.40  #外圆环宽度
    gap = 0.3  #内外圆环之间的间隙
    r_inner = r_outer - w_outer - gap  #内圆环半径
    w_inner = 0.40  #内圆环宽度

    # =========================================================================================
    # 绘制外层圆环
    # =========================================================================================
    wedges_out, _ = ax_pie.pie(
        maize_single,  # 输入数据
        radius=r_outer,  # 半径
        colors=color_list,  # 颜色
        startangle=90,  # 起始角度
        counterclock=False,  #顺时针绘制
        wedgeprops=dict(
            width=w_outer,  #环的宽度
            edgecolor='white',  #扇形之间的分割线颜色
            linewidth=1.5  #分割线的宽度
        )
    )

    # =========================================================================================
    # 绘制内层圆环
    # =========================================================================================
    wedges_in, _ = ax_pie.pie(
        wheat_single,  # 输入数据
        radius=r_inner,  #半径
        colors=color_list,  #颜色
        startangle=90,  # 起始角度
        counterclock=False,  #方向
        wedgeprops=dict(
            width=w_inner,  #内环的宽度
            edgecolor='white',  # 分割线颜色
            linewidth=1.5  #分割线宽度
        )
    )

    # =========================================================================================
    # 绘制装饰性虚线圆
    # =========================================================================================
    # 创建外层虚线圆
    circle_dash_out = patches.Circle((0, 0),  # 圆心坐标
                                     r_outer + 0.15,  #半径
                                     transform=ax_pie.transData,  #坐标系转换
                                     fill=False,  # 不填充颜色
                                     edgecolor='black',  #边框颜色
                                     linestyle='-.',  #点划线
                                     linewidth=1,  #线条粗细
                                     clip_on=False)  #允许图形超出坐标轴边界显示
    ax_pie.add_patch(circle_dash_out)  # 将创建好的外层虚线圆添加到坐标轴上
    # 创建内层虚线圆
    circle_dash_in = patches.Circle((0, 0),  # 圆心坐标
                                    r_inner + 0.15,  #半径
                                    transform=ax_pie.transData,  #坐标系转换
                                    fill=False,  # 不填充
                                    edgecolor='black',  # 黑色边框
                                    linestyle='-.',  # 点划线样式
                                    linewidth=1)  # 线条粗细
    ax_pie.add_patch(circle_dash_in)  # 将创建好的内层虚线圆添加到坐标轴上

    # =========================================================================================
    # 添加圆环标签文字
    # =========================================================================================
    # 外环标签
    ax_pie.text(0, r_outer + 0.15,  #文本坐标
                "maize",  # 文本内容
                ha='center',  # 水平居中对齐
                va='center',  # 垂直居中对齐
                fontsize=12,  # 字体大小
                backgroundcolor='white',  # 设置背景色
                fontweight='bold')  # 字体加粗

    # 内环标签
    ax_pie.text(0, r_inner + 0.15,  #文本坐标
                "wheat",  # 文本内容
                ha='center',  # 水平居中
                va='center',  # 垂直居中
                fontsize=12,  # 字体大小
                backgroundcolor='white',  #背景
                fontweight='bold')  # 字体加粗
    # =========================================================================================
    # # 数值标签
    # =========================================================================================

    for i, p in enumerate(maize_single):  # 遍历外圈单因子数据
        if p > 4:  #仅当占比大于4%时才显示
            #扇形中心的角度
            ang = (wedges_out[i].theta2 - wedges_out[i].theta1) / 2. + wedges_out[i].theta1
            r_label = r_outer - w_outer / 2  #标签显示的半径位置
            y = np.sin(np.deg2rad(ang)) * r_label  #标签 y 坐标
            x = np.cos(np.deg2rad(ang)) * r_label  #标签 x 坐标
            # 添加百分比文本
            ax_pie.text(x,
                        y,
                        f"{p}%",
                        ha='center',
                        va='center',
                        fontsize=9,
                        rotation=0)
    #遍历内圈数据
    for i, p in enumerate(wheat_single):
        if p > 4:  # 仅当占比大于 4% 时显示标签
            ang = (wedges_in[i].theta2 - wedges_in[i].theta1) / 2. + wedges_in[i].theta1  #角度
            r_label = r_inner - w_inner / 2  #半径位置
            y = np.sin(np.deg2rad(ang)) * r_label  # y 坐标
            x = np.cos(np.deg2rad(ang)) * r_label  #x 坐标
            # 添加百分比文本
            ax_pie.text(x,
                        y,
                        f"{p}%",
                        ha='center',
                        va='center',
                        fontsize=9,
                        rotation=0)
    #圆心文字
    ax_pie.text(0,
                0,
                "Single\nFactor",
                ha='center',
                va='center',
                fontsize=16,
                color='#5C6BC0',
                fontweight='bold')
    # =========================================================================================
    #图例
    # =========================================================================================

    # 添加图例区域的坐标轴
    ax_legend = fig.add_axes([0.15,
                              0.1,
                              0.25,
                              0.25])
    legend_cols = 3  #图例列数
    legend_rows = math.ceil(n_factors / legend_cols)  #行数

    ax_legend.set_xlim(0, legend_cols)  # x 范围
    ax_legend.set_ylim(0, legend_rows)  # y 范围
    ax_legend.axis('off')  #关闭坐标轴显示
    #遍历所有因子生成图例
    for idx, label in enumerate(labels):

        row_idx = legend_rows - 1 - (idx // legend_cols)  # 行索引
        col_idx = idx % legend_cols  # 列索引
        color = factor_colors[label]  #当前因子的颜色
        # 创建形块
        rect = patches.Rectangle((col_idx, row_idx),
                                 0.5,
                                 0.5,
                                 facecolor=color)
        ax_legend.add_patch(rect)  # 添加矩形块
        #添加文本
        ax_legend.text(col_idx + 0.6,
                       row_idx + 0.25,
                       label,
                       va='center',
                       fontsize=12)
    # =========================================================================================
    #颜色条
    # =========================================================================================
    # 添加颜色条的坐标轴，位置在最右侧
    ax_cbar = fig.add_axes([0.85,
                            0.15,
                            0.02,
                            0.6])
    # 创建垂直颜色条
    cb = matplotlib.colorbar.ColorbarBase(ax_cbar,
                                          cmap=custom_cmap,
                                          norm=norm,
                                          orientation='vertical')
    cb.ax.tick_params(labelsize=12)  #设置刻度标签字体大小
    # 保存
    png_path = os.path.join(save_dir, f"Scheme_{SELECTED_SCHEME}.png")
    pdf_path = os.path.join(save_dir, f"Scheme_{SELECTED_SCHEME}.pdf")
    plt.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.savefig(pdf_path, bbox_inches='tight')
# =========================================================================================
# ====================================== 4. 主程序执行 ========================================
# =========================================================================================
if __name__ == "__main__":
    base_dir = r"."  #保存路径
    #读取数据
    df_wheat_mat = pd.read_excel(r"geodetector_data.xlsx" , sheet_name='Wheat_Interaction_Matrix', index_col=0)
    df_maize_mat = pd.read_excel(r"geodetector_data.xlsx" , sheet_name='Maize_Interaction_Matrix', index_col=0)
    df_single = pd.read_excel(r"geodetector_data.xlsx" , sheet_name='Single_Factor_q', index_col=0)
    #提取特征名称
    dynamic_labels = df_wheat_mat.index.tolist()
    print(f"检测到的因子 ({len(dynamic_labels)}个): {dynamic_labels}")
    wheat_matrix_val = df_wheat_mat.values  #转换为 numpy 数组
    maize_matrix_val = df_maize_mat.values  #转换为 numpy 数组
    wheat_single_list = df_single['Wheat_Single_q'].tolist()  #转换为列表
    maize_single_list = df_single['Maize_Single_q'].tolist()  #转换为列表
    #调用绘图函数
    draw_geodetector_chart(
        wheat_matrix_val,  #交互矩阵数据
        maize_matrix_val,  # 交互矩阵数据
        wheat_single_list,  #单因子
        maize_single_list,  #单因子
        dynamic_labels,  #标签列表
        base_dir  #保存路径
    )