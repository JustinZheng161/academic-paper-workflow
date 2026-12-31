#库的导入
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
from matplotlib.patches import Wedge, Circle
from matplotlib.colors import Normalize
import matplotlib.cm as cm
from scipy.stats import pearsonr
import os
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
matplotlib.use('TkAgg')
matplotlib.rcParams['font.family'] = 'serif'
matplotlib.rcParams['font.serif'] = ['Times New Roman']
matplotlib.rcParams['axes.unicode_minus'] = False
#绘图函数定义
def plot_corr_matrix_enhanced(corr_matrix, p_matrix, cmap_name='RdBu_r', save_path=None, save_path1=None):
    n_vars = corr_matrix.shape[0]  # 获取变量的数量（矩阵的行数）
    var_names = corr_matrix.columns  # 获取变量的名称（矩阵的列名）

    fig, ax = plt.subplots(figsize=(13, 13))
    ax.set_aspect('equal')  # 设置坐标轴的纵横比为1，确保圆形看起来是圆的
    cmap = plt.get_cmap(cmap_name)  # 根据传入的名称获取颜色映射对象
    norm = Normalize(vmin=-1, vmax=1)  # 创建一个归一化对象，将数据范围-1到1映射到颜色范围0到1
#开始循环绘制图面元素
    # 循环遍历矩阵的每个单元格
    for i in range(n_vars):  # 遍历行
        for j in range(n_vars):  # 遍历列
            corr_val = corr_matrix.iloc[i, j]  # 获取(i, j)位置的相关系数值
            p_val = p_matrix.iloc[i, j]  # 获取(i, j)位置的p值
            if pd.isna(p_val):  # 检查p值是否是空值(NaN)
                p_val = 1.0  # 如果是空值，则将其设为1.0（不显著）
            color = cmap(norm(corr_val))  # 根据相关系数值和归一化规则获取颜色
            # 绘制上三角部分饼图部分
            if j >= i:  # 如果当前位置在主对角线或其上方
                angle = 360 * abs(corr_val)  # 根据相关系数的绝对值计算角度
                # 创建一个Wedge对象来可视化相关性大小
                wedge = Wedge((j, i), 0.30, 270, 270 + angle, facecolor=color)
                # 创建一个圆形(Circle)对象作为楔形的边框
                circle = Circle((j, i), 0.30, facecolor='none', edgecolor='black', linewidth=0.5)
                ax.add_patch(wedge)  # 将楔形添加到图表中
                ax.add_patch(circle)  # 将圆形边框添加到图表中
                # --- 根据p值确定显著性星号 ---
                if p_val < 0.001:
                    stars = '***'
                elif p_val < 0.01:
                    stars = '**'
                elif p_val < 0.05:
                    stars = '*'
                else:
                    stars = ''
                if stars:  # 如果有星号需要显示
                    # 在单元格中心上方一点的位置添加星号文本
                    ax.text(j, i + 0.03, stars, ha='center', va='center',fontsize=16, color='black')
            # 下三角区域的数值
            if j < i:  # 如果当前位置在主对角线下方
                # 在单元格中心直接显示格式化后的相关系数值
                ax.text(j, i, f'{corr_val:.2f}', ha='center', va='center',
                        fontsize=12, color=color)

    # 图面细节调整
    ax.set_xlim(-0.5, n_vars - 0.5)  # 设置x轴的范围
    ax.set_ylim(n_vars - 0.5, -0.5)  # 设置y轴的范围（反转以使(0,0)在左上角）
    ax.set_xticks(np.arange(n_vars))  # 设置x轴刻度的位置
    ax.set_yticks(np.arange(n_vars))  # 设置y轴刻度的位置
    ax.set_xticklabels(var_names, rotation=90, fontsize=16)  # 设置x轴的标签，旋转90度
    ax.set_yticklabels(var_names, fontsize=16)  # 设置y轴的标签
    ax.xaxis.tick_top()  # 将x轴的刻度线移到顶部
    ax.xaxis.set_label_position('top')  # 将x轴的标签位置移到顶部
    ax.tick_params(axis='both', which='both', length=0)  # 隐藏刻度线

    for spine in ax.spines.values():  # 遍历图表的四个边框
        spine.set_visible(True)  # 设置边框可见
        spine.set_linewidth(1)  # 设置边框线宽
        spine.set_color('#E0E0E0')  # 设置边框颜色为浅灰色
    ax.set_xticks(np.arange(n_vars + 1) - 0.5, minor=True)  # 设置次刻度，用于绘制网格线
    ax.set_yticks(np.arange(n_vars + 1) - 0.5, minor=True)  # 设置次刻度，用于绘制网格线
    ax.grid(which='minor', color='#E0E0E0', linestyle='-', linewidth=1)  # 启用并设置次网格线样式

    # 颜色条
    sm = cm.ScalarMappable(cmap=cmap, norm=norm)  # 创建一个可映射对象，用于生成颜色条
    sm.set_array([])  # 设置一个空数组，因为颜色映射是基于norm和cmap的
    cbar = plt.colorbar(sm, ax=ax, orientation='vertical', fraction=0.026, pad=0.02, shrink=1, aspect=35)
    cbar.set_label('Correlation Coefficient', size=14, fontname='Times New Roman')  # 设置颜色条的标签
    cbar.ax.tick_params(labelsize=11)  # 设置颜色条刻度标签的字体大小

    # 保存和显示
    plt.savefig(save_path, format='pdf', dpi=300, bbox_inches='tight')
    plt.savefig(save_path1, format='png', dpi=300, bbox_inches='tight')
    print(f"\n--- 图表已成功保存至: {save_path} ---")
    plt.show()


if __name__ == '__main__':
    excel_file_path = r"correlation_data.xlsx"  # 定义Excel文件路径
    # 定义一个包含多种配色方案的字典
    color_schemes_dict = {
        1: 'RdBu_r', 2: 'coolwarm', 3: 'bwr', 4: 'seismic', 5: 'PiYG',
        6: 'PRGn', 7: 'BrBG', 8: 'PuOr', 9: 'RdYlGn_r', 10: 'Spectral_r',11: 'viridis',12: 'inferno',13: 'plasma',14: 'magma',
    15: 'cividis',16: 'Blues',17: 'cubehelix', 18: 'gist_earth',19: 'terrain', 20: 'tab20',
    }
    color_choice = 20# 用户选择的配色方案编号
    output_directory = r"."  # 定义输出图表的文件夹路径
    selected_cmap_name = color_schemes_dict.get(color_choice, 'RdBu_r')  # 根据用户的选择获取配色方案名称，如果选择无效则默认为'RdBu_r'
    # 构建完整的文件保存路径和文件名
    save_filename = os.path.join(output_directory, f"correlation_{color_choice}.pdf")
    save_filename1 = os.path.join(output_directory, f"correlation_{color_choice}.png")
    df = pd.read_excel(excel_file_path)  # 从Excel文件读取数据到DataFrame
    corr_matrix = df.corr(method='pearson')  # 计算所选列的皮尔逊相关系数矩阵
    variable_names = df.columns  # 获取变量名称
    # 创建一个与相关矩阵同样大小的DataFrame，用于存储p值，并用0初始化
    p_matrix = pd.DataFrame(np.zeros_like(corr_matrix), columns=variable_names, index=variable_names)
    #循环计算每一对变量的p值
    for col1 in variable_names:  # 遍历第一个变量
        for col2 in variable_names:  # 遍历第二个变量
            # 计算两个变量之间的皮尔逊相关系数和p值
            corr, p_val = pearsonr(df[col1], df[col2])
            # 将计算出的p值存入p值矩阵的相应位置
            p_matrix.loc[col1, col2] = p_val
    # 调用绘图函数
    plot_corr_matrix_enhanced(corr_matrix, p_matrix,  # 传入相关矩阵和p值矩阵
                              cmap_name=selected_cmap_name,  # 传入选择的配色方案
                              save_path=save_filename,save_path1=save_filename1)  # 传入保存路径