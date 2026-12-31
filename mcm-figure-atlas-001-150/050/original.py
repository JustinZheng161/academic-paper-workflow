# =========================================================================================
# ====================================== 1. 环境设置 =======================================
# =========================================================================================
import pandas as pd
import numpy as np
import xgboost
import shap
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from sklearn.model_selection import train_test_split, GridSearchCV
import matplotlib
from matplotlib.lines import Line2D
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['axes.linewidth'] = 1.5
# =========================================================================================
# ======================================2.颜色库=======================================
# =========================================================================================
color_schemes = {
    1: {'cmap': 'viridis', 'bar_color': '#d62728'},
    2: {'cmap': 'plasma', 'bar_color': '#4682b4'},
    3: {'cmap': 'inferno', 'bar_color': '#17becf'},
    4: {'cmap': 'magma', 'bar_color': '#32cd32'},
    5: {'cmap': 'cividis', 'bar_color': '#dc143c'},
    6: {'cmap': 'coolwarm', 'bar_color': '#228b22'},
    7: {'cmap': 'bwr', 'bar_color': '#808000'},
    8: {'cmap': 'seismic', 'bar_color': '#daa520'},
    9: {'cmap': 'twilight', 'bar_color': '#ff8c00'},
    10: {'cmap': 'hsv', 'bar_color': '#2f4f4f'},
    11: {'cmap': 'jet', 'bar_color': '#333333'},
    12: {'cmap': 'rainbow', 'bar_color': '#808080'},
    13: {'cmap': 'Spectral', 'bar_color': '#9400d3'},
    14: {'cmap': 'RdYlBu', 'bar_color': '#8b008b'},
    15: {'cmap': 'RdYlGn', 'bar_color': '#4169e1'},
    16: {'cmap': 'PiYG', 'bar_color': '#000080'},
    17: {'cmap': 'PRGn', 'bar_color': '#ff4500'},
    18: {'cmap': 'BrBG', 'bar_color': '#b22222'},
    19: {'cmap': 'PuOr', 'bar_color': '#2e8b57'},
    20: {'cmap': 'RdGy', 'bar_color': '#00bfff'}
}
selected_scheme =1# 配色方案
# =========================================================================================
# ======================================3.阈值寻找辅助函数=======================================
# =========================================================================================
def find_knee_point(x_data, y_data):
    z = np.polyfit(x_data, y_data, 3)  #对数据进行多项式拟合，获取系数
    p = np.poly1d(z)  # 根据系数生成多项式函数
    roots = p.roots  # 计算多项式方程的所有根（即拟合线穿过0线的x值）
    real_roots = roots[np.isreal(roots)].real  #提取实数根并转为实数类型
    x_min, x_max = np.min(x_data), np.max(x_data)  #获取x数据的最小值和最大值
    # 筛选出在 x 数据范围内的根
    valid_roots = [r for r in real_roots if x_min <= r <= x_max]
    if len(valid_roots) > 0:  # 如果存在有效的交叉点
        #返回最小的那个根，即 X 轴上最左边的第一个交叉点
        return min(valid_roots)
    else:  # 如果拟合线在数据范围内没有穿过 0 线
        return np.median(x_data)  # 返回中位数作为默认值
# =========================================================================================
# ======================================4.蜂群图辅助函数=======================================
# =========================================================================================
def simple_beeswarm(x_values, nbins=40, width=0.1):
    hist_range = (np.min(x_values), np.max(x_values))  #数据的最小值和最大值范围
    if hist_range[0] == hist_range[1]:  # 如果最大值等于最小值
        hist_range = (hist_range[0] - 0.1, hist_range[1] + 0.1)  #手动扩展范围
    counts, edges = np.histogram(x_values, bins=nbins, range=hist_range)  #计算直方图，获取各区间的计数和边界
    bin_indices = np.digitize(x_values, edges) - 1  # 计算每个数据点所属的箱子索引
    bin_indices = np.clip(bin_indices, 0, nbins - 1)  #索引范围
    y_values = np.zeros_like(x_values)  #初始化Y轴抖动值
    max_count = counts.max()  # 获取直方图中的最大计数值
    if max_count == 0:  # 如果最大计数为0
        return np.random.uniform(-0.1, 0.1, len(x_values))  #返回随机噪声
    for i in range(len(counts)):  #遍历每一个直方图箱子
        idxs = np.where(bin_indices == i)[0]  #找到当前箱子内的所有数据点索引
        if len(idxs) == 0:   #如果当前箱子为空
            continue
        current_width = (counts[i] / max_count) * width  # 根据当前箱子的密度计算抖动宽度
        ys = np.linspace(-current_width, current_width, len(idxs))  # 在宽度范围内生成均匀分布的Y值
        np.random.shuffle(ys)  # 打乱Y值顺序
        y_values[idxs] = ys  # 将计算好的Y值赋给对应的数据点
    return y_values  # 返回计算好的Y轴抖动坐标
# =========================================================================================
# ======================================7.绘图函数数=======================================
# =========================================================================================
def plot_shap_analysis(shap_values_obj, X_data, y_data, target_name, scheme_idx):
    scheme = color_schemes[scheme_idx]  # 获取对应的配色方案
    current_cmap = plt.get_cmap(scheme['cmap'])  # 获取颜色映射对象
    bar_color = scheme['bar_color']  # 获取条形图颜色
    #参数配置
    aesthetic_params = {
        'suptitle_size': 22,  #总标题的字体大小
        'ax_label_size': 16,  # X轴和Y轴标签的字体大小
        'tick_label_size': 16,  #坐标轴刻度标签的字体大小
        'legend_size': 14,  # 图例内部文字的字体大小
        'cbar_label_size': 12,  # 颜色条侧边标签的字体大小
        'summary_cbar_width': 0.018,  # 左侧摘要图颜色条的宽度
        'summary_cbar_height_shrink': 1.0,  #左侧摘要图颜色条的高度缩放比例
        'summary_cbar_pad': 0.01,  # 左侧摘要图颜色条与图表之间的间距
        'dep_cbar_width': 0.005,  # 右侧依赖图颜色条的宽度
        'dep_cbar_height_shrink': 1.0,  # 右侧依赖图颜色条的高度缩放比例
        'dep_cbar_pad': 0.002,  #右侧依赖图颜色条与子图之间的间距
        'dep_cbar_tick_length': 1,  #右侧依赖图颜色条上的刻度线长度
        'grid_wspace': 0.45,  # 子图网格之间的水平间距
        'grid_hspace': 0.4  # 子图网格之间的垂直间距
    }
    #创建画布
    fig = plt.figure(figsize=(20, 15))
    gs = gridspec.GridSpec(3, #行
                           4, #列
                           figure=fig,
                           wspace=aesthetic_params['grid_wspace'],  #水平间距
                           hspace=aesthetic_params['grid_hspace'])  #垂直间距
    # =========================================================================================
    #左侧摘要图
    # =========================================================================================
    ax_main = fig.add_subplot(gs[:, :2])  #创建主子图

    mean_abs_shaps = np.abs(shap_values_obj.values).mean(axis=0)  # 计算每个特征的 SHAP 绝对值的平均值
    mean_shaps = shap_values_obj.values.mean(axis=0)  # 计算每个特征的 SHAP 平均值
    # 创建特征重要性数据框
    feature_importance_df = pd.DataFrame({
        'feature': X_data.columns,  # 特征名称
        'importance': mean_abs_shaps,  # 重要性数值
        'mean_signed': mean_shaps  # 平均值
    }).sort_values('importance', ascending=True)  # 按重要性升序排序


    ax_main.set_yticks(range(len(feature_importance_df)))  # 设置 Y 轴刻度位置
    # 设置 Y 轴标签
    ax_main.set_yticklabels(feature_importance_df['feature'],fontsize=aesthetic_params['tick_label_size'])
    # =========================================================================================
    #条形图部分
    # =========================================================================================

    ax_top = ax_main.twiny()  # 创建共享 Y 轴的顶部 X 轴

    # 绘制水平条形图，并接收返回的条形对象
    bars = ax_top.barh(
        range(len(feature_importance_df)),  # Y 轴坐标位置
        feature_importance_df['importance'],  # 条形的长度
        color=bar_color,  # 填充颜色
        alpha=0.6,  #条形的透明度
        height=0.7  # 条形的粗细
    )
    # ax_main.set_xlim(-800, 800) # 下方蜂巢图X 轴的显示范围
    ax_top.set_xlim(0, 300)  # 条形图的显示范围


    #遍历条形对象和对应的值
    for rect, mean_val in zip(bars, feature_importance_df['mean_signed']):
        width = rect.get_width()  # 获取条形的宽度
        label_text = f'{width:.3f}\n ({mean_val:+.3f})' # 格式化文本

        #添加数值标注
        ax_top.text(
            width * 1.01,  # X 坐标
            rect.get_y() + rect.get_height() / 2,  # Y 坐标
            label_text,  # 文本内容
            ha='left',  # 水平对齐
            va='center',  # 垂直对齐
            fontsize=14,  # 字体大小
            color=bar_color,  # 字体颜色
            fontweight='bold'  # 字体粗细
        )
    # 设置顶部 X 轴标签
    ax_top.set_xlabel("Mean Absolute SHAP Value (Global Importance)",fontsize=aesthetic_params['ax_label_size'])
    # 设置顶部 X 轴刻度字体大小
    ax_top.tick_params(axis='x', labelsize=aesthetic_params['tick_label_size'])
    ax_top.grid(False)  # 关闭顶部轴的网格线

    # =========================================================================================
    #蜂巢图绘制
    # =========================================================================================
    for i, feature_name in enumerate(feature_importance_df['feature']):  # 遍历每个特征
        original_idx = X_data.columns.get_loc(feature_name)  # 获取特征在原始数据中的索引
        shap_vals_for_feature = shap_values_obj.values[:, original_idx]  # 获取该特征的 SHAP 值
        feature_vals_for_color = X_data.iloc[:, original_idx]  # 获取该特征的原始特征值
        y_jitter = simple_beeswarm(shap_vals_for_feature, nbins=50, width=0.4)  # 计算 Y 轴的抖动偏移量
        # 绘制散点
        ax_main.scatter(
            shap_vals_for_feature,  # X坐标
            i + y_jitter,  # Y坐标
            c=feature_vals_for_color,  # 颜色依据
            cmap=current_cmap,  # 颜色
            s=15,  # 点的大小
            alpha=0.8,  # 透明度
            zorder=2
        )
    # 设置X 轴标签
    ax_main.set_xlabel("SHAP value (impact on model output)", fontsize=aesthetic_params['ax_label_size'])
    # 设置主 X 轴刻度字体大小
    ax_main.tick_params(axis='x', labelsize=aesthetic_params['tick_label_size'])
    #X 轴网格线
    ax_main.grid(True, axis='x', linestyle='--', alpha=0.6)
    # 摘要图颜色条
    fig.canvas.draw()  #更新布局以获取坐标
    ax_main_pos = ax_main.get_position()  # 获取主子图的位置信息
    cax_left = ax_main_pos.x1 + aesthetic_params['summary_cbar_pad']  #计算颜色条左侧位置
    # 计算颜色条底部位置
    cax_bottom = ax_main_pos.y0 + (ax_main_pos.height * (1 - aesthetic_params['summary_cbar_height_shrink']) / 2)
    # 添加新的坐标轴用于绘制颜色条
    cax = fig.add_axes([cax_left, cax_bottom,
                        aesthetic_params['summary_cbar_width'],
                        ax_main_pos.height * aesthetic_params['summary_cbar_height_shrink']])
    # 创建颜色归一化对象
    norm = plt.Normalize(vmin=X_data.values.min(), vmax=X_data.values.max())
    # 创建 ScalarMappable 对象
    sm = plt.cm.ScalarMappable(cmap=current_cmap, norm=norm)
    sm.set_array([])  # 设置空数组
    cbar = fig.colorbar(sm, cax=cax)  # 在指定轴上绘制颜色条
    # 设置颜色条标签
    cbar.set_label('Feature value',
                   rotation=90,  #文字旋转
                   labelpad=-15,  # 设置标签与颜色条的距离
                   fontsize=aesthetic_params['cbar_label_size'])  # 字体大小

    cbar.outline.set_visible(False)  # 隐藏颜色条周围的黑色边框线，使视觉效果更简洁
    cbar.set_ticks([])  # 将颜色条的刻度设置为空列表，即移除具体的数值刻度（SHAP图通常只展示高低趋势）

    # 颜色条顶部标记
    cbar.ax.text(0.6,  # X
                 1.02,  # Y
                 'High',  #文本内容
                 ha='center',  # 水平对齐
                 va='top',  # 垂直对齐
                 transform=cbar.ax.transAxes,  # 使用相对坐标系
                 fontsize=aesthetic_params['tick_label_size'])  #字体大小

    # 颜色条底部标记
    cbar.ax.text(0.6,  # X
                 -0.02,  # Y
                 'Low',  # 文本内容
                 ha='center',  # 水平对齐
                 va='bottom',  # 垂直对齐
                 transform=cbar.ax.transAxes,  # 使用相对坐标系
                 fontsize=aesthetic_params['tick_label_size'])  # 字体大小
    # =========================================================================================
    #右侧依赖图
    # =========================================================================================
    top_6_features = feature_importance_df['feature'].tail(6).iloc[::-1].tolist()  # 获取重要性最高的前 6 个特征
    axes_scatter = []  # 初始化依赖图子轴列表
    for i in range(3):  # 遍历行
        for j in range(2):  # 遍历列
            axes_scatter.append(fig.add_subplot(gs[i, j + 2]))  #添加子图到网格右侧区域

    for i, feature in enumerate(top_6_features):  # 遍历
        ax = axes_scatter[i]  # 获取当前子图对象
        feature_idx = X_data.columns.get_loc(feature)  # 获取特征索引
        x_col_data = X_data[feature]  # 获取特征数据
        y_col_data = shap_values_obj.values[:, feature_idx]  # 获取 SHAP 值
        # 绘制依赖图散点
        scatter = ax.scatter(x_col_data,
                             y_col_data,
                             c=y_data,
                             cmap=current_cmap,
                             s=25,
                             alpha=0.8)

        #  SHAP=0 的水平参考线
        ax.axhline(0,  #位置
                   color='gray',  #颜色
                   linestyle='--',  #样式
                   linewidth=1,  #宽度
                   alpha=0.7)  #透明度

        # 计算 3 阶多项式拟合系数
        z = np.polyfit(x_col_data, y_col_data, 3)
        p = np.poly1d(z)  # 生成多项式函数
        # 生成平滑的 X 轴坐标点
        x_range = np.linspace(x_col_data.min(),
                              x_col_data.max(),
                              100)
        # 绘制拟合曲线
        ax.plot(x_range,#x
                p(x_range),#y
                color='black',#颜色
                alpha=0.4, #透明度
                linewidth=2,#宽度
                linestyle='-')#样式


        fig.canvas.draw()  # 刷新画布
        ax_pos = ax.get_position()  # 获取子图位置
        cax_dep_left = ax_pos.x1 + aesthetic_params['dep_cbar_pad']  # 计算颜色条位置
        cax_dep_bottom = ax_pos.y0 + (ax_pos.height * (1 - aesthetic_params['dep_cbar_height_shrink']) / 2)
        # 添加颜色条坐标轴
        cax_dep = fig.add_axes([cax_dep_left,
                                cax_dep_bottom,
                                aesthetic_params['dep_cbar_width'],
                                ax_pos.height * aesthetic_params['dep_cbar_height_shrink']])
        cbar_dep = fig.colorbar(scatter, cax=cax_dep)  # 绘制颜色条
        cbar_dep.ax.set_title(target_name, fontsize=10)  # 设置颜色条标题为目标变量名
        cbar_dep.outline.set_visible(False)  # 隐藏边框
        # 设置刻度参数
        cbar_dep.ax.tick_params(axis='y', length=aesthetic_params['dep_cbar_tick_length'],
                                labelsize=aesthetic_params['tick_label_size'])


        ax.set_xlabel(feature, fontsize=aesthetic_params['ax_label_size'])  # 设置 X 轴标签
        ax.set_ylabel(f"SHAP", fontsize=12, labelpad=-8)  # 设置 Y 轴标签

        median_val = x_col_data.median()  # 计算特征中位数
        threshold_val = find_knee_point(x_col_data, y_col_data)  # 计算拟合线穿过SHAP=0的阈值点

        ax.axvline(median_val, color='black', linestyle='--', linewidth=1)  #绘制中位数垂直线
        ax.axvline(threshold_val, color='red', linestyle=':', linewidth=1.2)  #绘制阈值垂直线

        line_handles = [  # 创建自定义图例句柄
            Line2D([0], [0], color='black', lw=1, linestyle='--', label=f'Median: {median_val:.2f}'),  # 中位数图例
            Line2D([0], [0], color='red', lw=1, linestyle=':', label=f'Threshold: {threshold_val:.2f}'),  # 阈值图例
            Line2D([0], [0], color='black', lw=2, linestyle='-', alpha=0.4, label='Trend Fit')  # 新增：拟合线图例
        ]
        ax.legend(handles=line_handles, loc='best', fontsize=aesthetic_params['legend_size'])  # 添加图例
        ax.tick_params(axis='both', which='major', labelsize=aesthetic_params['tick_label_size'])  # 设置刻度大小

    # 保存
    plt.savefig(fr'shap_analysis_{selected_scheme}.png', dpi=300, bbox_inches='tight')
    plt.savefig(fr'shap_analysis_{selected_scheme}.pdf', dpi=300, bbox_inches='tight')


# =========================================================================================
# ====================================== 8.主程序执行 ========================================
# =========================================================================================
if __name__ == "__main__":
    excel_file_path = r'simulated_shap_data.xlsx'  #文件路径
    df = pd.read_excel(excel_file_path)  # 读取
    target_column = 'Target_Variable'  #目标变量
    feature_columns = [col for col in df.columns if col != target_column]  #获取特征列
    X = df[feature_columns]  #提取特征数据
    y = df[target_column]  #提取目标变量数据
    # 划分
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    param_grid = {'n_estimators': [100, 200, 300]}  #超参数搜索网格
    xgb_model = xgboost.XGBRegressor(objective='reg:squarederror', random_state=42)  # 初始化 XGBoost
    # 初始化网格搜索对象
    grid_search = GridSearchCV(
        estimator=xgb_model,  # 使用的模型
        param_grid=param_grid,  # 参数网格
        scoring='neg_mean_squared_error',  # 评分标准
        cv=3, verbose=1, n_jobs=-1  #交叉验证
    )
    grid_search.fit(X_train, y_train)  # 在训练集上进行拟合
    model = grid_search.best_estimator_  #获取最佳模型实例
    #计算 SHAP
    explainer = shap.TreeExplainer(model)  #创建树模型解释器
    shap_values = explainer(X_test)  #计算测试集的 SHAP 值
    #调用绘图函数
    plot_shap_analysis(
        shap_values_obj=shap_values,  # 传入SHAP 对象
        X_data=X_test,  # 测试集特征数据
        y_data=y_test,  #测试集目标数据
        target_name=target_column,  # 目标变量名称
        scheme_idx=selected_scheme,  # 配色方案
    )