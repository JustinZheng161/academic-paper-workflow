# 美赛绘图源代码：001–150

这是公开的编号图源索引，与编号 PDF 一一对应。素材提供者已确认有权再分发；001–091 保留原源码及其原有权属，未附原始许可证，不以本仓 MIT 许可证重新授权第三方材料。092–150 为独立绘制的补充示例，使用本仓 MIT 许可证。示意数据不得冒充研究结论。本目录不包含研究数据或原示例工作簿。

原始代码 original.py 供核对；render.py 为已用于生成旧图谱的路径/输出适配版本。请在隔离的本地环境内先检查原脚本，再运行。需要示例工作簿的编号，按 index.json 中的 ZIP 路径和 SHA256 将对应工作簿放到同一编号目录；不要把示例数据作为实测。

环境：Python，NumPy，Matplotlib，SciPy，pandas，scikit-learn，openpyxl，PyMuPDF，按具体源脚本补充依赖；中文字体按机器安装 Noto Sans CJK。

原素材与手册 001–091（其中 038、039、048、050、058 为已保留原代码但未成功复现、PDF 使用手册原图）；092–150 为补充图例，编号入口调用共享原生成器，避免复制 59 次。

[下载完整编号 PDF（001–150）](美赛图形风格图谱_001-150编号版.pdf)。用 index.csv 或 index.json 查找；下方为可点击编号和对应源文件。Agent 可按编号下载对应源码，不需要登录。

### Agent 快速过滤（不等于当前运行验证）

- `rerender_class=independent_example`：59 个独立补充例（092–150），运行时需同时下载 `shared/`。
- `rerender_class=generated_no_workbook_listed`：77 个以前由源码生成、未列外部工作簿的例子；仍需安装依赖并在本机复核。
- `rerender_class=external_workbook_required`：9 个以前由源码生成、但需要未附工作簿的例子；仅下载 GitHub 不足以复现。
- `rerender_class=handbook_image_fallback`：5 个仅采用手册原图的例子，原码保留但没有成功复现。五个也缺外部工作簿。
- `requires_external_workbook=true` 共 14 个：037, 038, 039, 041, 042, 044, 045, 047, 048, 050, 055, 056, 058, 065。没有授权数据时只用于观察风格，不声称可复现。

可用 `jq -r '.[] | select(.requires_external_workbook == false and .handbook_image_fallback == false) | [.number,.style,.entry] | @tsv' index.json` 直接列出 136 个未列外部工作簿的可选入口。此过滤依据索引记录，不代表全部已在新环境重新执行成功。

| 编号 | 图形风格 | 来源 | 源文件 | 运行条件 |
|---|---|---|---|---|
| 001 | 和弦关系图 | 原图汇总 | [入口](001/render.py) · [源码](001/original.py) | 未列工作簿 |
| 002 | 多层环形热图 | 原图汇总 | [入口](002/render.py) · [源码](002/original.py) | 未列工作簿 |
| 003 | 环形云雨图 | 原图汇总 | [入口](003/render.py) · [源码](003/original.py) | 未列工作簿 |
| 004 | 相关网络矩阵 | 原图汇总 | [入口](004/render.py) · [源码](004/original.py) | 未列工作簿 |
| 005 | 三元组成图 | 原图汇总 | [入口](005/render.py) · [源码](005/original.py) | 未列工作簿 |
| 006 | 双角热图与分层环 | 原图汇总 | [入口](006/render.py) · [源码](006/original.py) | 未列工作簿 |
| 007 | 对角切分热图 | 原图汇总 | [入口](007/render.py) · [源码](007/original.py) | 未列工作簿 |
| 008 | 径向山脊图 | 原图汇总 | [入口](008/render.py) · [源码](008/original.py) | 未列工作簿 |
| 009 | 层级旭日图 | 原图汇总 | [入口](009/render.py) · [源码](009/original.py) | 未列工作簿 |
| 010 | 分组边际回归图 | 原图汇总 | [入口](010/render.py) · [源码](010/original.py) | 未列工作簿 |
| 011 | 分组置信椭圆图 | 原图汇总 | [入口](011/render.py) · [源码](011/original.py) | 未列工作簿 |
| 012 | 分面山脊散点图 | 原图汇总 | [入口](012/render.py) · [源码](012/original.py) | 未列工作簿 |
| 013 | 三维曲面与投影 | 原图汇总 | [入口](013/render.py) · [源码](013/original.py) | 未列工作簿 |
| 014 | 径向堆叠柱图 | 原图汇总 | [入口](014/render.py) · [源码](014/original.py) | 未列工作簿 |
| 015 | 多面板云雨图 | 原图汇总 | [入口](015/render.py) · [源码](015/original.py) | 未列工作簿 |
| 016 | 聚类树与热图 | 原图汇总 | [入口](016/render.py) · [源码](016/original.py) | 未列工作簿 |
| 017 | 多组相关椭圆矩阵 | 原图汇总 | [入口](017/render.py) · [源码](017/original.py) | 未列工作簿 |
| 018 | 双侧镜像气泡图 | 原图汇总 | [入口](018/render.py) · [源码](018/original.py) | 未列工作簿 |
| 019 | 扇形相关矩阵 | 原图汇总 | [入口](019/render.py) · [源码](019/original.py) | 未列工作簿 |
| 020 | 三维密度山脊 | 原图汇总 | [入口](020/render.py) · [源码](020/original.py) | 未列工作簿 |
| 021 | 六边形密度与边际图 | 原图汇总 | [入口](021/render.py) · [源码](021/original.py) | 未列工作簿 |
| 022 | 分面区间预测图 | 原图汇总 | [入口](022/render.py) · [源码](022/original.py) | 未列工作簿 |
| 023 | 多组流场等高线 | 原图汇总 | [入口](023/render.py) · [源码](023/original.py) | 未列工作簿 |
| 024 | 轨迹与三面投影 | 原图汇总 | [入口](024/render.py) · [源码](024/original.py) | 未列工作簿 |
| 025 | 弧形网络图 | 原图汇总 | [入口](025/render.py) · [源码](025/original.py) | 未列工作簿 |
| 026 | 环形误差棒柱图 | 原图汇总 | [入口](026/render.py) · [源码](026/original.py) | 未列工作簿 |
| 027 | 多层平行坐标图 | 原图汇总 | [入口](027/render.py) · [源码](027/original.py) | 未列工作簿 |
| 028 | 双轴水文分面图 | 原图汇总 | [入口](028/render.py) · [源码](028/original.py) | 未列工作簿 |
| 029 | 蜂群与贡献排序图 | 原图汇总 | [入口](029/render.py) · [源码](029/original.py) | 未列工作簿 |
| 030 | 分面模型校准图 | 原图汇总 | [入口](030/render.py) · [源码](030/original.py) | 未列工作簿 |
| 031 | 分面双变量响应图 | 原图汇总 | [入口](031/render.py) · [源码](031/original.py) | 未列工作簿 |
| 032 | 分组森林图 | 原图汇总 | [入口](032/render.py) · [源码](032/original.py) | 未列工作簿 |
| 033 | 环状分区流带图 | 原图汇总 | [入口](033/render.py) · [源码](033/original.py) | 未列工作簿 |
| 034 | 立体矩阵柱图 | 原图汇总 | [入口](034/render.py) · [源码](034/original.py) | 未列工作簿 |
| 035 | 分面概率密度图 | 原图汇总 | [入口](035/render.py) · [源码](035/original.py) | 未列工作簿 |
| 036 | 分层环形关联图 | 原图汇总 | [入口](036/render.py) · [源码](036/original.py) | 未列工作簿 |
| 037 | 旭日图 | 手册案例 | [入口](037/render.py) · [源码](037/original.py) | 缺工作簿 |
| 038 | 和弦图 | 手册案例 | [入口](038/original.py) · [源码](038/original.py) | 仅手册图／缺工作簿 |
| 039 | 三元散点图 | 手册案例 | [入口](039/original.py) · [源码](039/original.py) | 仅手册图／缺工作簿 |
| 040 | 堆叠面积图 | 手册案例 | [入口](040/render.py) · [源码](040/original.py) | 未列工作簿 |
| 041 | 多层环形热图 | 手册案例 | [入口](041/render.py) · [源码](041/original.py) | 缺工作簿 |
| 042 | 堆叠条形图与箱线图 | 手册案例 | [入口](042/render.py) · [源码](042/original.py) | 缺工作簿 |
| 043 | 百分比堆叠图 | 手册案例 | [入口](043/render.py) · [源码](043/original.py) | 未列工作簿 |
| 044 | 环形雨云图 | 手册案例 | [入口](044/render.py) · [源码](044/original.py) | 缺工作簿 |
| 045 | 双向子弹图与环形图 | 手册案例 | [入口](045/render.py) · [源码](045/original.py) | 缺工作簿 |
| 046 | 南丁格尔玫瑰图 | 手册案例 | [入口](046/render.py) · [源码](046/original.py) | 未列工作簿 |
| 047 | 双三角热图与环形图 | 手册案例 | [入口](047/render.py) · [源码](047/original.py) | 缺工作簿 |
| 048 | Mantel 检验网络图 | 手册案例 | [入口](048/original.py) · [源码](048/original.py) | 仅手册图／缺工作簿 |
| 049 | 径向堆叠图 | 手册案例 | [入口](049/render.py) · [源码](049/original.py) | 未列工作簿 |
| 050 | SHAP 组合图 | 手册案例 | [入口](050/original.py) · [源码](050/original.py) | 仅手册图／缺工作簿 |
| 051 | 径向山脊图 | 手册案例 | [入口](051/render.py) · [源码](051/original.py) | 未列工作簿 |
| 052 | 六边形分箱回归图 | 手册案例 | [入口](052/render.py) · [源码](052/original.py) | 未列工作簿 |
| 053 | 三维曲面图 | 手册案例 | [入口](053/render.py) · [源码](053/original.py) | 未列工作簿 |
| 054 | 龙卷风图 | 手册案例 | [入口](054/render.py) · [源码](054/original.py) | 未列工作簿 |
| 055 | 扇形相关矩阵 | 手册案例 | [入口](055/render.py) · [源码](055/original.py) | 缺工作簿 |
| 056 | 对角分割热图 | 手册案例 | [入口](056/render.py) · [源码](056/original.py) | 缺工作簿 |
| 057 | 相关性热图 | 手册案例 | [入口](057/render.py) · [源码](057/original.py) | 未列工作簿 |
| 058 | 冗余分析双标图 | 手册案例 | [入口](058/original.py) · [源码](058/original.py) | 仅手册图／缺工作簿 |
| 059 | 气泡矩阵图 | 手册案例 | [入口](059/render.py) · [源码](059/original.py) | 未列工作簿 |
| 060 | 相关椭圆矩阵 | 手册案例 | [入口](060/render.py) · [源码](060/original.py) | 未列工作簿 |
| 061 | 双三角热图 | 手册案例 | [入口](061/render.py) · [源码](061/original.py) | 未列工作簿 |
| 062 | 二维核密度图 | 手册案例 | [入口](062/render.py) · [源码](062/original.py) | 未列工作簿 |
| 063 | 泰勒图 | 手册案例 | [入口](063/render.py) · [源码](063/original.py) | 未列工作簿 |
| 064 | 帕累托前沿图 | 手册案例 | [入口](064/render.py) · [源码](064/original.py) | 未列工作簿 |
| 065 | 山脊图与回归散点图 | 手册案例 | [入口](065/render.py) · [源码](065/original.py) | 缺工作簿 |
| 066 | 直方密度图 | 手册案例 | [入口](066/render.py) · [源码](066/original.py) | 未列工作簿 |
| 067 | 经验分布图 | 手册案例 | [入口](067/render.py) · [源码](067/original.py) | 未列工作簿 |
| 068 | 小提琴箱线图 | 手册案例 | [入口](068/render.py) · [源码](068/original.py) | 未列工作簿 |
| 069 | 雨云图 | 手册案例 | [入口](069/render.py) · [源码](069/original.py) | 未列工作簿 |
| 070 | 区间带图 | 手册案例 | [入口](070/render.py) · [源码](070/original.py) | 未列工作簿 |
| 071 | ROC 曲线 | 手册案例 | [入口](071/render.py) · [源码](071/original.py) | 未列工作簿 |
| 072 | 残差散点图 | 手册案例 | [入口](072/render.py) · [源码](072/original.py) | 未列工作簿 |
| 073 | 一致性分析图 | 手册案例 | [入口](073/render.py) · [源码](073/original.py) | 未列工作簿 |
| 074 | 等高线图 | 手册案例 | [入口](074/render.py) · [源码](074/original.py) | 未列工作簿 |
| 075 | 平行坐标图 | 手册案例 | [入口](075/render.py) · [源码](075/original.py) | 未列工作簿 |
| 076 | 折线图 | 手册案例 | [入口](076/render.py) · [源码](076/original.py) | 未列工作簿 |
| 077 | 双色差值图 | 手册案例 | [入口](077/render.py) · [源码](077/original.py) | 未列工作簿 |
| 078 | 双轴组合图 | 手册案例 | [入口](078/render.py) · [源码](078/original.py) | 未列工作簿 |
| 079 | 混淆矩阵 | 手册案例 | [入口](079/render.py) · [源码](079/original.py) | 未列工作簿 |
| 080 | 精确率召回率曲线 | 手册案例 | [入口](080/render.py) · [源码](080/original.py) | 未列工作簿 |
| 081 | 校准曲线 | 手册案例 | [入口](081/render.py) · [源码](081/original.py) | 未列工作簿 |
| 082 | 分组柱状图 | 手册案例 | [入口](082/render.py) · [源码](082/original.py) | 未列工作簿 |
| 083 | 哑铃图 | 手册案例 | [入口](083/render.py) · [源码](083/original.py) | 未列工作簿 |
| 084 | 雷达图 | 手册案例 | [入口](084/render.py) · [源码](084/original.py) | 未列工作簿 |
| 085 | 收敛曲线 | 手册案例 | [入口](085/render.py) · [源码](085/original.py) | 未列工作簿 |
| 086 | 边缘分布散点图 | 手册案例 | [入口](086/render.py) · [源码](086/original.py) | 未列工作簿 |
| 087 | 协方差椭圆图 | 手册案例 | [入口](087/render.py) · [源码](087/original.py) | 未列工作簿 |
| 088 | 三元图 | 手册案例 | [入口](088/render.py) · [源码](088/original.py) | 未列工作簿 |
| 089 | 森林图 | 手册案例 | [入口](089/render.py) · [源码](089/original.py) | 未列工作簿 |
| 090 | 分位数图 | 手册案例 | [入口](090/render.py) · [源码](090/original.py) | 未列工作簿 |
| 091 | 自助法分布图 | 手册案例 | [入口](091/render.py) · [源码](091/original.py) | 未列工作簿 |
| 092 | 三维表面形貌与等高线 | Skills 补充图例 | [入口](092/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 093 | 半透明双曲面与线框对照 | Skills 补充图例 | [入口](093/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 094 | 六边形分箱与条件分位线 | Skills 补充图例 | [入口](094/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 095 | 多组箱线图 · 须 1.5 IQR | Skills 补充图例 | [入口](095/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 096 | 预测–实际一致性散点图 | Skills 补充图例 | [入口](096/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 097 | 事件驱动共享时间轴图 | Skills 补充图例 | [入口](097/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 098 | 区间排名条形图 · 90% PI | Skills 补充图例 | [入口](098/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 099 | 双系列随机效应排名点图 | Skills 补充图例 | [入口](099/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 100 | 消融差值与等效区间图 | Skills 补充图例 | [入口](100/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 101 | 瀑布图 | Skills 补充图例 | [入口](101/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 102 | 发散点线图 | Skills 补充图例 | [入口](102/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 103 | 预算–性能曲线 | Skills 补充图例 | [入口](103/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 104 | 斜率图 | Skills 补充图例 | [入口](104/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 105 | 排名热图 | Skills 补充图例 | [入口](105/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 106 | 多线误差条图 | Skills 补充图例 | [入口](106/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 107 | 并列条带散点图 | Skills 补充图例 | [入口](107/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 108 | 甘特图 | Skills 补充图例 | [入口](108/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 109 | 事件栅格图 | Skills 补充图例 | [入口](109/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 110 | 多集合交集图 · UpSet | Skills 补充图例 | [入口](110/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 111 | 矩形树图 | Skills 补充图例 | [入口](111/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 112 | 桑基流量图 | Skills 补充图例 | [入口](112/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 113 | 冲积图 | Skills 补充图例 | [入口](113/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 114 | 气泡散点图 | Skills 补充图例 | [入口](114/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 115 | 三集合韦恩图 | Skills 补充图例 | [入口](115/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 116 | 多层次概念框架图 | Skills 补充图例 | [入口](116/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 117 | 同心圆辐射式因素图 | Skills 补充图例 | [入口](117/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 118 | 分支汇聚式建模路线图 | Skills 补充图例 | [入口](118/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 119 | 领域机制循环图 · 水循环 | Skills 补充图例 | [入口](119/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 120 | 分层有向食物网 · 能量流 | Skills 补充图例 | [入口](120/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 121 | 技术路线图 | Skills 补充图例 | [入口](121/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 122 | 算法流程图 · 收敛判断 | Skills 补充图例 | [入口](122/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 123 | 方法流水线图 | Skills 补充图例 | [入口](123/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 124 | 端到端模型流水线图 | Skills 补充图例 | [入口](124/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 125 | 多阶段训练流程图 | Skills 补充图例 | [入口](125/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 126 | 系统架构图 | Skills 补充图例 | [入口](126/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 127 | 深度学习模型架构图 | Skills 补充图例 | [入口](127/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 128 | 残差模块计算图 | Skills 补充图例 | [入口](128/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 129 | 量子门线路图 | Skills 补充图例 | [入口](129/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 130 | 双工况三维剖切对照图 | Skills 补充图例 | [入口](130/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 131 | 神经网络剪枝拓扑对照图 | Skills 补充图例 | [入口](131/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 132 | 邻接矩阵图 | Skills 补充图例 | [入口](132/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 133 | 误差热图 | Skills 补充图例 | [入口](133/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 134 | 单因素敏感性曲线 | Skills 补充图例 | [入口](134/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 135 | 里程碑时间轴 | Skills 补充图例 | [入口](135/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 136 | 地铁线路式站点图 | Skills 补充图例 | [入口](136/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 137 | 辐射星型网络 | Skills 补充图例 | [入口](137/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 138 | 括号式层级图 | Skills 补充图例 | [入口](138/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 139 | 金字塔层级图 | Skills 补充图例 | [入口](139/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 140 | 实体关系图 · ER | Skills 补充图例 | [入口](140/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 141 | 跨部门泳道图 | Skills 补充图例 | [入口](141/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 142 | 状态机图 | Skills 补充图例 | [入口](142/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 143 | 迭代闭环图 | Skills 补充图例 | [入口](143/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 144 | 数据血缘图 | Skills 补充图例 | [入口](144/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 145 | 决策树 | Skills 补充图例 | [入口](145/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 146 | 鱼骨因果图 | Skills 补充图例 | [入口](146/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 147 | 故障树 | Skills 补充图例 | [入口](147/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 148 | 五问追因链 · 5 Why | Skills 补充图例 | [入口](148/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 149 | 四象限决策矩阵 | Skills 补充图例 | [入口](149/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
| 150 | 局部剖面与放大框 | Skills 补充图例 | [入口](150/render.py) · [源码](shared/atlas_generator.py) | 独立补充例 |
