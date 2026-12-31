import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm
import matplotlib.patches as mpatches
import matplotlib
matplotlib.use('TkAgg')
matplotlib.rcParams['pdf.fonttype'] = 42#这个设置是在结果保存为pdf文件时使用，让图面的文本部分可以编辑
matplotlib.rcParams['ps.fonttype'] = 42
#颜色库
color_schemes = [
    {
        'name': '1',
        'palette': {'Total': "#055980", 'Train': '#ff6361', 'Test': '#ffa600'}  #用于设置每一层山脊图的颜色
    },
    {
        'name': '2',
        'palette': {'Total': '#D7263D', 'Train': '#F46036', 'Test': '#2E294E'}
    },
    {
        'name': '3',
        'palette': {'Total': '#1A4314', 'Train': '#2E572A', 'Test': '#5A8228'}
    },
    {
        'name': '4',
        'palette': {'Total': '#001B2E', 'Train': '#294C60', 'Test': '#5A8F7B'}
    },
    {
        'name': '5',
        'palette': {'Total': '#3c096c', 'Train': '#7b2cbf', 'Test': '#9d4edd'}
    },
    {
        'name': '6',
        'palette': {'Total': '#6a040f', 'Train': '#a8202f', 'Test': '#e85d04'}
    },
    {
        'name': '7',
        'palette': {'Total': '#006d77', 'Train': '#83c5be', 'Test': '#edf6f9'}
    },
    {
        'name': '8',
        'palette': {'Total': '#343a40', 'Train': '#adb5bd', 'Test': '#ffca3a'}
    },
    {
        'name': '9',
        'palette': {'Total': '#c9184a', 'Train': '#ff758f', 'Test': '#ffb3c1'}
    },
    {
        'name': '10',
        'palette': {'Total': '#6f5e53', 'Train': '#977f6f', 'Test': '#c2a594'}
    },
    {
        'name': '11',
        'palette': {'Total': '#084594', 'Train': '#4292c6', 'Test': '#9ecae1'}
    },
    {
        'name': '12',
        'palette': {'Total': '#00224D', 'Train': '#414D6B', 'Test': '#838089'}
    },
    {
        'name': '13',
        'palette': {'Total': '#252525', 'Train': '#737373', 'Test': '#e66101'}
    },
    {
        'name': '14',
        'palette': {'Total': '#3a5a40', 'Train': '#84a98c', 'Test': '#d08c60'}
    },
    {
        'name': '15',
        'palette': {'Total': '#543005', 'Train': '#bf812d', 'Test': '#dfc27d'}
    }
]

#每一个轴的名称标注，顺时针设置
categories = ['SSO', 'CMO', 'CO', 'MCNO', 'CB', 'OV', 'DB', 'RD', 'DD', 'BI']
num_vars = len(categories)  #轴的数量

#每一层山脊图的数值
data_sets = {
    'Total': [69.5, 14.5, 24.1, 8.4, 33.2, 23.6, 14.8, 17.7, 46.1, 5.7],
    'Train': [69.4, 16.9, 24.3, 9.4, 36.1, 23.8, 15.2, 17.1, 48.5, 5.7],
    'Test': [69.7, 8.7, 26.0, 5.7, 26.2, 23.0, 13.7, 18.8, 40.5, 5.7]
}

# 每一层山脊图的半径
base_radii = {'Total': 90, 'Train': 55, 'Test': 20}
sigma = 0.14  # 定义正态分布的标准差，用于控制山脊图的宽
height_scale = 0.12  # 定义一个缩放因子，用于控制山脊图的高
# 使用颜色库里的每一种颜色来进行绘图
for index, scheme in enumerate(color_schemes):
    current_colors = scheme['palette']  # 颜色库里面定义的调色板
    print(f"正在生成第 {index + 1}/{len(color_schemes)} 张图: 使用 '{scheme['name']}' 配色")  #处理进度
    fig, ax = plt.subplots(
        figsize=(12, 12),  #整个图的大小
        subplot_kw=dict(polar=True)  # 设置子图的特定属性，这里指定子图为极坐标系
    )
    fig.set_facecolor('white')  # 设置背景颜色为白色
    # 使用np.linspace函数生成一个等差数列，作为每个类别在极坐标图上的角度（弧度制）
    angles = np.linspace(
        np.pi / 2,  #起始点，np.pi / 2 弧度等于 90°，即图的正上方
        -1.5 * np.pi,  # 结束点，-1.5 * np.pi 弧度等于 -270°
        num_vars,  # 在起始点和结束点之间要生成的样本数量，即类别的总数
        endpoint=False  # endpoint: 如果为False，则不包含结束点。这可以防止最后一个点与起始点重叠
    )
    layer_order = {'Total': 0, 'Train': 1, 'Test': 2}  # 定义绘图的层次顺序，数值越大，越靠上

    for name in ['Total', 'Train', 'Test']:
        base_radius = base_radii[name]  # 获取当前数据集的基础半径
        data = data_sets[name]  # 获取当前数据集的数值列表
        color = current_colors[name]  # 获取当前数据集的颜色
        z = layer_order[name]  # 获取当前数据集的绘图层次

        for i, value in enumerate(data):
            mu_angle = angles[i]  # 获取当前山脊的中心角度
            hump_angles = np.linspace(
                mu_angle - 3.5 * sigma,  # 山脊的起始角度。从中心点向逆时针方向偏移3.5个标准差
                mu_angle + 3.5 * sigma,  # 山脊的结束角度。从中心点向顺时针方向偏移3.5个标准差
                100  # num: 在此角度范围内生成100个点，以确保绘制出的曲线足够平滑
            )
            # norm.pdf(...) 函数根据正态分布（高斯分布）的公式，计算出一系列山脊形状的高度值
            pdf_values = norm.pdf(
                hump_angles,  #输入的一系列角度值，即山脊底座的x轴坐标
                loc=mu_angle,  #  location(位置)，即正态分布的均值μ。这里设为山峦的中心角度，决定了山脊的最高点位置
                scale=sigma  #standard deviation(标准差)σ。这里控制了山脊的宽度
            )
            hump_radii = base_radius + value * pdf_values * height_scale# 计算山脊外轮廓上每一点的最终半径值
            inner_radii = np.full_like(hump_angles, base_radius)# 创建一个数组，用作山脊内边缘的半径，其所有值都等于基础半径
            # 使用fill_between函数填充山脊的内、外轮廓之间的区域，形成可见的形状
            ax.fill_between(
                hump_angles,  # 填充区域的x轴坐标
                inner_radii,  #填充区域的下边界
                hump_radii,  # 填充区域的上边界
                color=color,  #颜色
                zorder=z  # 绘图的层次顺序
            )
    #每个山脊的数值标签
    for name in ['Total', 'Train', 'Test']:
        base_radius = base_radii[name]  # 获取当前数据集的基础半径
        data = data_sets[name]  # 获取当前数据集的数值
        # 遍历每个数值，添加标签
        for i, value in enumerate(data):
            mu_angle = angles[i]  # 获取山脊的中心角度
            peak_radius = base_radius + value * norm.pdf(mu_angle, mu_angle, sigma) * height_scale  # 计算山脊顶峰的半径位置
            angle_deg = (np.rad2deg(mu_angle) + 360) % 360  # 将中心角度从弧度转换为0-360度的角度值
            rotation = angle_deg - 90  # 计算文本的基础旋转角度，使其与径向线垂直
            while rotation < -90:  # 调整旋转角度，确保在-90到90度之间，避免文本倒置
                rotation += 180
            while rotation > 90:
                rotation -= 180
            if 180 < angle_deg < 360:  # 对于图左半部分的标签，再次旋转180度使其朝外
                rotation += 180
            ax.text(mu_angle, peak_radius + 3.5,  # 在计算出的位置放置文本
                    f'{value:.1f}%', ha='center', va='center',  # 设置文本内容、水平和垂直对齐
                    fontsize=9, fontfamily='Times New Roman',  # 设置字体大小和字体样式
                    fontweight='bold', rotation=rotation)  # 设置字体粗细和旋转角度

    max_radius_for_lines = 120  # 轴最大半径
    line_start_radius = base_radii['Test']  # 轴起始半径
    # 绘制出轴线/径向线
    for angle in angles:
        ax.plot(
            [angle, angle],  # 线的起始和结束角度，保持不变以画出直线
            [line_start_radius, max_radius_for_lines],  # 线的起始和结束半径，定义了线的长度
            color='gray',  #线的颜色
            linestyle='--',  # 线的样式
            linewidth=0.8,  # 线的宽度
            zorder=-1  # 绘图顺序
        )
    label_radius_category = 128  # 每一个类别标注的半径位置
    # 为每个类别添加文本标签
    for angle, label in zip(angles, categories):
        ax.text(angle, label_radius_category, label,  # 在指定角度和半径处进行类别标注
                ha='center', va='center', fontsize=14,  # 设置对齐方式和字体大小
                fontfamily='Times New Roman', rotation=0)  # 字体样式与旋转的角度

    ax.set_ylim(0, 140)  # 整个图的半径范围
    ax.spines['polar'].set_visible(False)  # 隐藏最外圈的圆形边框
    ax.grid(False)  # 关闭极坐标的网格线
    ax.set_yticklabels([])  # 隐藏半径轴的刻度标签
    ax.set_xticks([])  # 隐藏角度轴的刻度标签
    #图例
    legend_colors = [current_colors['Test'], current_colors['Train'], current_colors['Total']]  # 定义图例的颜色顺序
    legend_labels = ['Test', 'Train', 'Total']  # 定义图例的文本标注的顺序
    patches = [mpatches.Patch(color=color, label=label) for color, label in zip(legend_colors, legend_labels)]  # 创建图例所需的色块和文本标注
    # 在整个图上创建一个图例
    fig.legend(
        handles=patches,  # 指定图例中要显示的项目
        loc='center left',  # 图例的哪一部分会与指定坐标对齐
        bbox_to_anchor=(0.8, 0.65),  # 图例的精确位置
        frameon=True,  # 是否在图例外面加上图框
        fontsize=12,  # 图例中文字的字体大小
        labelspacing=1.2,  # 图例中的垂直间距
        prop={'family': 'Times New Roman'}  #设置图例文本样式
    )
    fig.tight_layout(pad=3)  # 整整体布局
    plt.subplots_adjust(left=0.05, right=0.8, top=0.95, bottom=0.15)  # 微调图的边距，为图例和文本标注留出空间
    save_path = fr'plot_scheme_{index + 1}.png'  # 定义当前图片的保存路径和文件名
    plt.savefig(save_path, dpi=300, bbox_inches='tight')  # 将图表保存到文件，设置分辨率为300dpi，并裁剪掉空白边缘
    plt.close(fig)  # 关闭，释放内存
