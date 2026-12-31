# =========================================================================================
# ====================================== 1. 环境设置 =======================================
# =========================================================================================
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, FancyBboxPatch
import pandas as pd
import numpy as np
import matplotlib
from matplotlib.lines import Line2D
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
# =========================================================================================
# ======================================2.颜色库=======================================
# =========================================================================================
COLOR_SCHEMES = {
    1: {
        'sub_max': '#FFA500', 'sub_95': '#FFFACD', 'sub_mean': '#800000',
        'slr_2100': '#4169E1', 'slr_2050': '#87CEEB', 'slr_curr': '#000080',
        'pie': ['#EBCBCB', '#FFFAFA', '#D49A9A', '#C67E7E', '#B06666']
    },
    2: {
        'sub_max': '#E63946', 'sub_95': '#F1FAEE', 'sub_mean': '#1D3557',
        'slr_2100': '#457B9D', 'slr_2050': '#A8DADC', 'slr_curr': '#1D3557',
        'pie': ['#F4A261', '#E76F51', '#2A9D8F', '#264653', '#E9C46A']
    },
    3: {
        'sub_max': '#2A9D8F', 'sub_95': '#E9C46A', 'sub_mean': '#264653',
        'slr_2100': '#F4A261', 'slr_2050': '#E76F51', 'slr_curr': '#6D597A',
        'pie': ['#8AB17D', '#B5E48C', '#99D98C', '#76C893', '#52B69A']
    },
    4: {
        'sub_max': '#D00000', 'sub_95': '#FFBA08', 'sub_mean': '#3F0F0F',
        'slr_2100': '#005F73', 'slr_2050': '#0A9396', 'slr_curr': '#001219',
        'pie': ['#94D2BD', '#E9D8A6', '#EE9B00', '#CA6702', '#BB3E03']
    },
    5: {
        'sub_max': '#5F0F40', 'sub_95': '#9A031E', 'sub_mean': '#FB8B24',
        'slr_2100': '#0F4C5C', 'slr_2050': '#E36414', 'slr_curr': '#5F0F40',
        'pie': ['#E29578', '#FFDDD2', '#83C5BE', '#006D77', '#EDF6F9']
    },
    6: {
        'sub_max': '#335C67', 'sub_95': '#FFF3B0', 'sub_mean': '#E09F3E',
        'slr_2100': '#9E2A2B', 'slr_2050': '#540B0E', 'slr_curr': '#335C67',
        'pie': ['#7400B8', '#6930C3', '#5E60CE', '#5390D9', '#4EA8DE']
    },
    7: {
        'sub_max': '#606C38', 'sub_95': '#FEFAE0', 'sub_mean': '#283618',
        'slr_2100': '#BC6C25', 'slr_2050': '#DDA15E', 'slr_curr': '#606C38',
        'pie': ['#CCD5AE', '#E9EDC9', '#FAEDCD', '#D4A373', '#FEFAE0']
    },
    8: {
        'sub_max': '#463F3A', 'sub_95': '#F4F3EE', 'sub_mean': '#8A817C',
        'slr_2100': '#BCB8B1', 'slr_2050': '#E0AFA0', 'slr_curr': '#463F3A',
        'pie': ['#F0E6EF', '#D7E3FC', '#CCDBFD', '#C1D3FE', '#B6CCFE']
    },
    9: {
        'sub_max': '#003049', 'sub_95': '#FDF0D5', 'sub_mean': '#669BBC',
        'slr_2100': '#780000', 'slr_2050': '#C1121F', 'slr_curr': '#003049',
        'pie': ['#F72585', '#B5179E', '#7209B7', '#560BAD', '#480CA8']
    },
    10: {
        'sub_max': '#0081A7', 'sub_95': '#FDFCDC', 'sub_mean': '#00AFB9',
        'slr_2100': '#F07167', 'slr_2050': '#FED9B7', 'slr_curr': '#0081A7',
        'pie': ['#CDB4DB', '#FFC8DD', '#FFAFCC', '#BDE0FE', '#A2D2FF']
    },
    11: {
        'sub_max': '#50514F', 'sub_95': '#F25F5C', 'sub_mean': '#FFE066',
        'slr_2100': '#247BA0', 'slr_2050': '#70C1B3', 'slr_curr': '#50514F',
        'pie': ['#EDF2F4', '#8D99AE', '#EF233C', '#D90429', '#2B2D42']
    },
    12: {
        'sub_max': '#3D5A80', 'sub_95': '#98C1D9', 'sub_mean': '#E0FBFC',
        'slr_2100': '#EE6C4D', 'slr_2050': '#293241', 'slr_curr': '#3D5A80',
        'pie': ['#FFBE0B', '#FB5607', '#FF006E', '#8338EC', '#3A86FF']
    },
    13: {
        'sub_max': '#1A535C', 'sub_95': '#4ECDC4', 'sub_mean': '#F7FFF7',
        'slr_2100': '#FF6B6B', 'slr_2050': '#FFE66D', 'slr_curr': '#1A535C',
        'pie': ['#54478C', '#2C699A', '#048BA8', '#0DB39E', '#16DB93']
    },
    14: {
        'sub_max': '#0D3B66', 'sub_95': '#FAF0CA', 'sub_mean': '#F4D35E',
        'slr_2100': '#EE964B', 'slr_2050': '#F95738', 'slr_curr': '#0D3B66',
        'pie': ['#FF9F1C', '#FFBF69', '#FFFFFF', '#CBF3F0', '#2EC4B6']
    },
    15: {
        'sub_max': '#582F0E', 'sub_95': '#7F4F24', 'sub_mean': '#936639',
        'slr_2100': '#A68A64', 'slr_2050': '#B6AD90', 'slr_curr': '#333D29',
        'pie': ['#C2C5AA', '#A4AC86', '#656D4A', '#414833', '#333D29']
    },
    16: {
        'sub_max': '#22223B', 'sub_95': '#4A4E69', 'sub_mean': '#9A8C98',
        'slr_2100': '#C9ADA7', 'slr_2050': '#F2E9E4', 'slr_curr': '#22223B',
        'pie': ['#E01A4F', '#F15946', '#F9C22E', '#53B3CB', '#0C090D']
    },
    17: {
        'sub_max': '#6F1D1B', 'sub_95': '#99582A', 'sub_mean': '#BB9457',
        'slr_2100': '#FFE6A7', 'slr_2050': '#432818', 'slr_curr': '#6F1D1B',
        'pie': ['#000000', '#14213D', '#FCA311', '#E5E5E5', '#FFFFFF']
    },
    18: {
        'sub_max': '#2B2D42', 'sub_95': '#8D99AE', 'sub_mean': '#EDF2F4',
        'slr_2100': '#EF233C', 'slr_2050': '#D90429', 'slr_curr': '#2B2D42',
        'pie': ['#FF595E', '#FFCA3A', '#8AC926', '#1982C4', '#6A4C93']
    },
    19: {
        'sub_max': '#03071E', 'sub_95': '#370617', 'sub_mean': '#6A040F',
        'slr_2100': '#9D0208', 'slr_2050': '#D00000', 'slr_curr': '#DC2F02',
        'pie': ['#E85D04', '#F48C06', '#FAA307', '#FFBA08', '#FFD000']
    },
    20: {
        'sub_max': '#D9ED92', 'sub_95': '#B5E48C', 'sub_mean': '#99D98C',
        'slr_2100': '#76C893', 'slr_2050': '#52B69A', 'slr_curr': '#34A0A4',
        'pie': ['#168AAD', '#1A759F', '#1E6091', '#184E77', '#0F2C42']
    },
   21: {
        'sub_max': '#D90429', 'sub_95': '#EF233C', 'sub_mean': '#8D99AE',
        'slr_2100': '#2B2D42', 'slr_2050': '#8D99AE', 'slr_curr': '#EDF2F4',
        'pie': ['#2B2D42', '#8D99AE', '#EDF2F4', '#EF233C', '#D90429']
    },
    22: {
        'sub_max': '#606C38', 'sub_95': '#283618', 'sub_mean': '#FEFAE0',
        'slr_2100': '#BC6C25', 'slr_2050': '#DDA15E', 'slr_curr': '#606C38',
        'pie': ['#DDA15E', '#BC6C25', '#283618', '#606C38', '#FEFAE0']
    },
    23: {
        'sub_max': '#006D77', 'sub_95': '#83C5BE', 'sub_mean': '#EDF6F9',
        'slr_2100': '#E29578', 'slr_2050': '#FFDDD2', 'slr_curr': '#006D77',
        'pie': ['#EDF6F9', '#83C5BE', '#006D77', '#FFDDD2', '#E29578']
    },
    24: {
        'sub_max': '#3D405B', 'sub_95': '#81B29A', 'sub_mean': '#F2CC8F',
        'slr_2100': '#E07A5F', 'slr_2050': '#F4F1DE', 'slr_curr': '#3D405B',
        'pie': ['#E07A5F', '#3D405B', '#81B29A', '#F2CC8F', '#F4F1DE']
    },
    25: {
        'sub_max': '#CC5803', 'sub_95': '#E2711D', 'sub_mean': '#FF9505',
        'slr_2100': '#FFB627', 'slr_2050': '#FFC971', 'slr_curr': '#CC5803',
        'pie': ['#1F1300', '#CC5803', '#FF9505', '#FFC971', '#FFFFFF']
    },
    26: {
        'sub_max': '#540D6E', 'sub_95': '#EE4266', 'sub_mean': '#FFD23F',
        'slr_2100': '#3BCEAC', 'slr_2050': '#0EAD69', 'slr_curr': '#540D6E',
        'pie': ['#540D6E', '#EE4266', '#FFD23F', '#3BCEAC', '#0EAD69']
    },
    27: {
        'sub_max': '#003566', 'sub_95': '#FFC300', 'sub_mean': '#FFD60A',
        'slr_2100': '#000814', 'slr_2050': '#001D3D', 'slr_curr': '#003566',
        'pie': ['#FFC300', '#FFD60A', '#003566', '#001D3D', '#000814']
    },
    28: {
        'sub_max': '#4A0404', 'sub_95': '#9B2226', 'sub_mean': '#AE2012',
        'slr_2100': '#BB3E03', 'slr_2050': '#CA6702', 'slr_curr': '#EE9B00',
        'pie': ['#9B2226', '#AE2012', '#CA6702', '#EE9B00', '#E9D8A6']
    },
    29: {
        'sub_max': '#22577A', 'sub_95': '#38A3A5', 'sub_mean': '#57CC99',
        'slr_2100': '#80ED99', 'slr_2050': '#C7F9CC', 'slr_curr': '#22577A',
        'pie': ['#C7F9CC', '#80ED99', '#57CC99', '#38A3A5', '#22577A']
    },
    30: {
        'sub_max': '#7400B8', 'sub_95': '#6930C3', 'sub_mean': '#5E60CE',
        'slr_2100': '#5390D9', 'slr_2050': '#4EA8DE', 'slr_curr': '#48BFE3',
        'pie': ['#56CFE1', '#64DFDF', '#72EFDD', '#80FFDB', '#7400B8']
    },
    31: {
        'sub_max': '#355070', 'sub_95': '#6D597A', 'sub_mean': '#B56576',
        'slr_2100': '#E56B6F', 'slr_2050': '#EAAC8B', 'slr_curr': '#355070',
        'pie': ['#EAAC8B', '#E56B6F', '#B56576', '#6D597A', '#355070']
    },
    32: {
        'sub_max': '#8C2F39', 'sub_95': '#B23A48', 'sub_mean': '#FCB9B2',
        'slr_2100': '#FED0BB', 'slr_2050': '#461220', 'slr_curr': '#8C2F39',
        'pie': ['#461220', '#8C2F39', '#B23A48', '#FED0BB', '#FCB9B2']
    },
    33: {
        'sub_max': '#495057', 'sub_95': '#6C757D', 'sub_mean': '#ADB5BD',
        'slr_2100': '#CED4DA', 'slr_2050': '#DEE2E6', 'slr_curr': '#343A40',
        'pie': ['#212529', '#343A40', '#495057', '#6C757D', '#ADB5BD']
    },
    34: {
        'sub_max': '#0D1B2A', 'sub_95': '#1B263B', 'sub_mean': '#415A77',
        'slr_2100': '#778DA9', 'slr_2050': '#E0E1DD', 'slr_curr': '#0D1B2A',
        'pie': ['#E0E1DD', '#778DA9', '#415A77', '#1B263B', '#0D1B2A']
    },
    35: {
        'sub_max': '#5F0F40', 'sub_95': '#9A031E', 'sub_mean': '#FB8B24',
        'slr_2100': '#E36414', 'slr_2050': '#0F4C5C', 'slr_curr': '#5F0F40',
        'pie': ['#0F4C5C', '#5F0F40', '#9A031E', '#FB8B24', '#E36414']
    },
    36: {
        'sub_max': '#583101', 'sub_95': '#603808', 'sub_mean': '#6F4518',
        'slr_2100': '#8B5E34', 'slr_2050': '#A47148', 'slr_curr': '#BC8A5F',
        'pie': ['#D4A276', '#E7BC91', '#F3D5B5', '#FFEDB3', '#583101']
    },
    37: {
        'sub_max': '#231942', 'sub_95': '#5E548E', 'sub_mean': '#9F86C0',
        'slr_2100': '#BE95C4', 'slr_2050': '#E0B1CB', 'slr_curr': '#231942',
        'pie': ['#E0B1CB', '#BE95C4', '#9F86C0', '#5E548E', '#231942']
    },
    38: {
        'sub_max': '#001219', 'sub_95': '#005F73', 'sub_mean': '#0A9396',
        'slr_2100': '#94D2BD', 'slr_2050': '#E9D8A6', 'slr_curr': '#EE9B00',
        'pie': ['#CA6702', '#BB3E03', '#AE2012', '#9B2226', '#001219']
    },
    39: {
        'sub_max': '#FF595E', 'sub_95': '#FF924C', 'sub_mean': '#FFCA3A',
        'slr_2100': '#C5CA30', 'slr_2050': '#8AC926', 'slr_curr': '#36949D',
        'pie': ['#1982C4', '#4267AC', '#565AA0', '#6A4C93', '#FF595E']
    },
    40: {
        'sub_max': '#10002B', 'sub_95': '#240046', 'sub_mean': '#3C096C',
        'slr_2100': '#5A189A', 'slr_2050': '#7B2CBF', 'slr_curr': '#9D4EDD',
        'pie': ['#C77DFF', '#E0AAFF', '#F0E6EF', '#9D4EDD', '#10002B']
    }
}
SCHEME_ID = 1  #选择配色方案
colors = COLOR_SCHEMES.get(SCHEME_ID, COLOR_SCHEMES[1])  # 获取颜色方案
# =========================================================================================
# ======================================3.内嵌饼图绘制函数=======================================
# =========================================================================================
def draw_styled_pie_chart(fig, box_position, df_pie):
    ax = fig.add_axes(box_position)  # 在图形的指定位置添加一个新的坐标轴
    ax.axis('off')  # 不显示边框和刻度
    bg_color = '#EEEEEE'  # 背景颜色
    border_color = '#A0A0A0'  # 边框颜色
    # 创建背景
    fancy_box = FancyBboxPatch(
        (0, 0),  # 左下角坐标
        1,  # 宽
        1,  #高度
        boxstyle="round,"# 样式
                 "pad=-0.005,"# 内边距
                 "rounding_size=0.03",  #圆角大小
        facecolor=bg_color,  # 填充颜色
        edgecolor=border_color,  # 边框颜色
        linewidth=0.8,  # 线宽
        transform=ax.transAxes,  # 坐标系
        zorder=0,  # 设图层顺序，
        mutation_scale=1  # 设置变形比例
    )
    ax.add_patch(fancy_box)  # 添加到坐标轴上
    #===========提取数据====================
    labels = df_pie['Continent'].tolist()  # 获取标签
    sizes_max = df_pie['Max_Percent'].tolist()  # 获取最大百分比数据
    sizes_95 = df_pie['95th_Percent'].tolist()  # 获取95分位数百分比数据

    current_pie_colors = colors['pie']  # 获取当前配色方案中的饼图颜色列表
    # 绘制外层饼图
    wedges1, texts1, autotexts1 = ax.pie(
        sizes_max,  # 数据
        radius=0.9,  # 半径
        colors=current_pie_colors,  #颜色
        startangle=0,  # 起始角度
        #扇形区域属性
        wedgeprops=dict(width=0.25,  # 宽度
                        edgecolor='white',  # 边缘颜色
                        linewidth=1),  # 线宽
        autopct='%1.0f%%',  # 百分比显示格式
        pctdistance=0.85,  # 百分比标签距离圆心的距离
    )
    # 绘制内层饼图
    wedges2, texts2, autotexts2 = ax.pie(
        sizes_95,  # 数据
        radius=0.6,  # 半径
        colors=current_pie_colors,  # 颜色
        startangle=0,  # 起始角度
        wedgeprops=dict(width=0.25,  # 宽度
                        edgecolor='white',  # 边缘
                        linewidth=1),  # 线宽
        autopct='%1.0f%%',  # 百分比
        pctdistance=0.75,  # 标签距离
    )
    # 遍历所有百分比文本
    for t in autotexts1 + autotexts2:
        t.set_fontsize(14)  # 字体大小
        t.set_color('black')  # 字体颜色
        t.set_fontweight('normal')  # 字体粗细
    #标题文本
    ax.text(0.5,  #x坐标
            0.96,  # y坐标
            "Continent subsidence distribution",  # 文本内容
            ha='center',  # 水平对齐
            va='top',  # 垂直对齐
            fontsize=14,  # 字体大小
            color='black',  # 颜色
            transform=ax.transAxes)  # 坐标系
    # 注释文本
    ax.annotate('Maximum',  # 文本
                xy=(-0.7, 0.55),  # 箭头指向的坐标点
                xytext=(-0.95, 0.8),  # 文本显示的坐标点
                # 箭头属性
                arrowprops=dict(arrowstyle="-",  # 样式
                                color='black',  # 颜色
                                lw=0.8),  # 线宽
                fontsize=14,  # 字体大小
                ha='center')  # 水平居中
    # 注释文本
    ax.annotate('95th\npercentile',  # 文本
                xy=(0.35, 0.35),  # 箭头指向
                xytext=(0.85, 0.75),  # 文本显示
                arrowprops=dict(arrowstyle="-",  # 箭头样式
                                color='black',  # 颜色
                                lw=0.8),  # 线宽
                fontsize=14,  # 字体大小
                ha='center')  # 水平居中
    # 图例显示的顺序索引
    legend_order_indices = [0,1, 2,3,4]
    reordered_handles = [Patch(facecolor=current_pie_colors[i],  # 创建重排序后的图例句柄列表
                               edgecolor='black',  # 边缘
                               linewidth=0.5,  # 线宽
                               label=labels[i]) for i in legend_order_indices]  # 对应标签
    # 创建图例
    leg = ax.legend(handles=reordered_handles,#指定要显示的图例句柄列表
                    loc='lower center',  # 位置
                    bbox_to_anchor=(0.5, -0.02),  #位置
                    ncol=3,  # 列
                    frameon=False,  # 不显示图例边框
                    fontsize=14,  # 字体大小
                    handlelength=1.2,  # 图例句柄长度
                    handleheight=0.7,  # 图例句柄高度
                    columnspacing=0.8,  # 列间距
                    handletextpad=0.4)  # 图例形状和文本的间距
    ax.set_aspect('equal')  #设置坐标轴纵横比
# =========================================================================================
# ======================================4.组合图例绘制函数=======================================
# =========================================================================================
def draw_combined_legend(fig, box_position):
    ax = fig.add_axes(box_position)  # 添加坐标轴
    ax.axis('off')  # 关闭坐标轴显示
    bg_color = '#EEEEEE'  # 背景色
    border_color = '#A0A0A0'  # 边框色
    # 创建背景矩形
    fancy_box = FancyBboxPatch(
        (0, 0), # 位置
        1, # 宽
        1,  # 高
        boxstyle="round,pad=-0.005,rounding_size=0.03",  # 样式
        facecolor=bg_color,  # 填充色
        edgecolor=border_color,  # 边框色
        linewidth=0.8,  # 线宽
        transform=ax.transAxes,  # 坐标系
        zorder=0,  # 图层顺序
        mutation_scale=1  # 变形比例
    )
    ax.add_patch(fancy_box)  # 添加背景
    # 创建图例句柄列表
    handles_sub = [
        Patch(facecolor=colors['sub_mean'],  # 颜色
              edgecolor='black',  # 边框颜色黑色
              linewidth=0.5,  # 线宽
              label='Mean'),  # 标签
        Patch(facecolor=colors['sub_95'], edgecolor='black', linewidth=0.5, label='95th percentile'),
        Patch(facecolor=colors['sub_max'], edgecolor='black', linewidth=0.5, label='Maximum'),
    ]
    handles_slr = [
        Patch(facecolor=colors['slr_curr'], edgecolor='black', linewidth=0.5, label='Current'),
        Patch(facecolor=colors['slr_2050'], edgecolor='black', linewidth=0.5, label='2050'),
        Patch(facecolor=colors['slr_2100'], edgecolor='black', linewidth=0.5, label='2100'),
    ]
    # 创建图例
    leg1 = ax.legend(handles=handles_sub,  #指定要显示的图例句柄列表
                     title='Subsidence rates',  # 标题
                     loc='upper left',  # 位置
                     bbox_to_anchor=(0.02, 1.02),  # 位置
                     frameon=False,  # 无边框
                     fontsize=14,  # 字体大小
                     title_fontsize=14,  # 标题字体大小
                     labelspacing=0.2,  # 标签间距
                     borderaxespad=0.5,  # 边界间距
                     handletextpad=0.4)  # 图例形状和文本的间距
    ax.add_artist(leg1)  # 添加图例对象
    # 创建图例
    leg2 = ax.legend(handles=handles_slr,  #指定要显示的图例句柄列表
                     title='gSLR rates',  # 标题
                     loc='upper left',  # 位置
                     bbox_to_anchor=(0.02, 0.58),  # 位置
                     frameon=False,  # 无边框
                     fontsize=14,  # 字体大小
                     title_fontsize=14,  # 标题大小
                     labelspacing=0.2,  # 标签间距
                     borderaxespad=0.5,  # 边界间距
                     handletextpad=0.4)  # 图例形状和文本的间距
    ax.add_artist(leg2)  # 添加图例

    line_x = 0.55  # 定义线条的x坐标
    line_y_top = 0.25  # 顶部y坐标
    line_y_bottom = 0.08  # 底部y坐标
    # 创建折线对象
    line = Line2D([line_x, line_x + 0.05, line_x + 0.05, line_x],  # 对应的x坐标点
                  [line_y_top, line_y_top, line_y_bottom, line_y_bottom],  # 对应的y坐标点
                  color='black',  # 黑色
                  linewidth=0.8,  # 线宽
                  transform=ax.transAxes)  # 坐标系
    ax.add_line(line)  # 添加线条
    # 添加文本
    ax.text(line_x + 0.08,  #x位置
            (line_y_top + line_y_bottom) / 2,  # y位置
            'SSP2-4.5',  # 文本内容
            va='center',  # 垂直居中
            ha='left',  # 水平左对齐
            fontsize=14,  # 字体大小
            transform=ax.transAxes)  # 坐标系变换

# =========================================================================================
# ======================================5.双向子弹图+百分比环图组合图绘制函数=======================================
# =========================================================================================
def plot_delta_chart(df, df_pie):
    fig = plt.figure(figsize=(15, 14))  # 创建图形
    # 添加网格布局
    gs = fig.add_gridspec(1,  # 行
                          3,  # 列
                          width_ratios=[6, 1.2, 3],  # 列宽比例
                          wspace=0.05)  # 列间距

    ax_sub = fig.add_subplot(gs[0])  # 左侧子图
    ax_mid = fig.add_subplot(gs[1])  # 中间子图
    ax_slr = fig.add_subplot(gs[2])  # 右侧子图

    y_pos = np.arange(len(df))  # 生成y轴位置数组
    h_large = 0.8  # 大柱子的高度
    h_med = 0.5  # 中柱子的高度
    h_small = 0.25  # 小柱子的高度

    for i in range(len(df)):  # 遍历每一行数据
        if i % 2 == 0:  # 如果是偶数行
            # 左图绘制背景色带
            ax_sub.axhspan(i - 0.5,  # y 轴的起始坐标
                           i + 0.5,  # y 轴的结束坐标
                           color='#F0F0F0',  # 填充颜色
                           zorder=0)
            ax_slr.axhspan(i - 0.5, i + 0.5, color='#F0F0F0', zorder=0)  # 右图绘制背景色带
            ax_mid.axhspan(i - 0.5, i + 0.5, color='#F0F0F0', zorder=0)  # 中图绘制背景色带
    # 绘制左侧最大值水平条形图
    ax_sub.barh(y_pos,  #y
                df['Sub_Max'],  # 数据
                height=h_large,  # 高度
                color=colors['sub_max'],  # 颜色
                label='Maximum',  # 标签
                zorder=2)
    ax_sub.barh(y_pos, df['Sub_95'], height=h_med, color=colors['sub_95'], label='95th percentile', zorder=3)  # 绘制95分位数条形图
    ax_sub.barh(y_pos, df['Sub_Mean'], height=h_small, color=colors['sub_mean'], label='Mean', zorder=4)  # 绘制均值条形图

    ax_sub.set_xlim(0, 18)  # x轴范围
    ax_sub.invert_xaxis()  # 反转x轴方向
    ax_sub.set_ylim(-0.8, len(df) - 0.2)  # y轴范围
    # 网格线
    ax_sub.grid(axis='x',  #x轴
                linestyle='-',  # 实线
                alpha=0.5,  # 透明度
                color='gray')  # 灰色
    ax_sub.spines['right'].set_visible(True)  # 显示右侧边框
    ax_sub.spines['top'].set_visible(False)  # 隐藏顶部边框
    ax_sub.spines['left'].set_visible(False)  # 隐藏左侧边框
    ax_sub.spines['bottom'].set_visible(False)  # 隐藏底部边框
    ax_sub.tick_params(left=False,  # 隐藏左侧刻度线
                       labelleft=False,  # 隐藏左侧标签
                       bottom=False,  # 隐藏底部刻度
                       labeltop=True,  # 显示顶部标签
                       top=False,  # 隐藏顶部刻度线
                       right=False,  # 隐藏右侧刻度线
                       labelsize=16)  # 标签字体大小
    # 设置标题
    ax_sub.set_title(r'Subsidence rate ($cm \cdot yr^{-1}$)',  #文本内容
                     pad=15,  # 标题距离
                     fontsize=16)  # 字体大小
    # 绘制垂直辅助线
    ax_sub.axvline(0.5,  # x坐标
                   color='black',  # 黑色
                   linewidth=1,  # 线宽
                   linestyle='--',  # 虚线
                   zorder=200)
    # 绘制2100
    ax_slr.barh(y_pos,  #y坐标
                df['SLR_2100'],  # 数据
                height=h_large,  # 高度
                color=colors['slr_2100'],  # 颜色
                label='2100',  # 标签
                zorder=2)
    ax_slr.barh(y_pos, df['SLR_2050'], height=h_med, color=colors['slr_2050'], label='2050', zorder=3)  # 绘制2050
    ax_slr.barh(y_pos, df['SLR_Current'], height=h_small, color=colors['slr_curr'], label='Current', zorder=4)  # 绘制当前

    ax_slr.set_xlim(0, 1.2)  # x轴范围
    ax_slr.set_ylim(-0.8, len(df) - 0.2)  # y轴范围
    # x轴网格线
    ax_slr.grid(axis='x',  # x轴
                linestyle='-',  # 实线
                alpha=0.5,  # 透明度
                color='gray')  # 灰色
    ax_slr.spines['left'].set_visible(True)  # 显示左侧边框
    ax_slr.spines['top'].set_visible(False)  # 隐藏顶部边框
    ax_slr.spines['right'].set_visible(False)  # 隐藏右侧边框
    ax_slr.spines['bottom'].set_visible(False)  # 隐藏底部边框
    ax_slr.tick_params(left=False,  # 隐藏左侧刻度线
                       labelleft=False,  # 隐藏左侧标签
                       bottom=False,  # 隐藏底部刻度
                       labeltop=True,  # 显示顶部标签
                       top=False,  # 隐藏顶部刻度线
                       labelsize=16)  # 标签大小
    # 设置标题
    ax_slr.set_title(r'SLR ($cm \cdot yr^{-1}$)',  #文本
                     pad=15,  # 距离
                     fontsize=16)  # 字体大小

    ax_mid.set_ylim(-0.8, len(df) - 0.2)  # 中间子图y轴范围
    ax_mid.axis('off')  # 关闭坐标轴显示
    for i, name in enumerate(df['Delta']):  # 遍历称
        ax_mid.text(0.5,  # x坐标
                    i,  # y坐标
                    name,  # 文本
                    ha='center',  # 水平
                    va='center',  # 垂直
                    fontsize=16,  # 字体
                    color='black')  # 颜色
    # 调用绘制饼图函数
    draw_styled_pie_chart(fig,
                          [0.13,  # 左
                           0.12,#下
                           0.28,#宽
                           0.30],#高
                          df_pie)  # 数据
    # 调用图例函数
    draw_combined_legend(fig,  [0.15, 0.45,0.14, 0.14])
     #子标题
    fig.text(0.12,  # x
             0.92,  # y
             'c',  # 文本
             fontsize=24,  # 字体大小
             fontweight='bold')  # 粗体
    # 添加右侧图表的箭头
    ax_slr.annotate('',  # 文本
                    xy=(1.1, 28),  # 箭头尖端位置
                    xytext=(1.3, 28),  # 箭头尾端位置
                    arrowprops=dict(facecolor='black',  # 填充黑色
                                    arrowstyle='->',  # 箭头样式
                                    lw=1.5),  # 线宽
                    annotation_clip=False)  # 允许绘制在坐标轴外
    # 添加左侧图表的箭头
    ax_sub.annotate('',  # 文本
                    xy=(0.5, -1.5),  # 箭头尖端
                    xytext=(0.5, -2.5),  # 箭头尾端
                    arrowprops=dict(facecolor='black',  # 黑色
                                    arrowstyle='->',  # 样式
                                    lw=1.5),  # 线宽
                    annotation_clip=False)  # 允许绘制在坐标轴外

    plt.subplots_adjust(wspace=0.01)  # 调整子图间距
    # 保存
    plt.savefig(fr'Delta_{SCHEME_ID}.png', dpi=300, bbox_inches='tight')
    plt.savefig(fr'Delta_{SCHEME_ID}.pdf', format='pdf', bbox_inches='tight')
# =========================================================================================
# ======================================6.执行部分=======================================
# =========================================================================================
if __name__ == "__main__":
    excel_filename = r'Delta_Data.xlsx'  # 文件路径

    df_bar = pd.read_excel(excel_filename, sheet_name='Bar_Data')  # 读取柱状图数据
    df_pie_data = pd.read_excel(excel_filename, sheet_name='Pie_Data')  # 读取饼图数据
    df_data = df_bar.iloc[::-1].reset_index(drop=True)  # 数据反转
    plot_delta_chart(df_data, df_pie_data)  # 调用绘图函数