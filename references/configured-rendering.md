# 执行配置和可验证范围

项目从[配置模板](figure-style-template.json)开始，先看目标参考图并提取实际参数。通用解析模块 `scripts/figure_style.py` 支持配置接入；按本稿真实数据另写相应绘图代码，不把合成测试脚本视为学术绘图范例。

运行 `python -m unittest discover -s tests -v` 检验配置解析和绘图输出。合成生成器与夹具只置于 tests/，仅用于程序回归，不作为图形排版、顶刊质量或美赛获奖标准的展示。

| 键 | 实际作用 |
|---|---|
| `canvas.width_mm`、`canvas.aspect_ratio` | 测试渲染的 SVG/PDF/PNG 的物理版宽及宽高比（宽÷高） |
| `typography.family`、`typography.point_sizes` | 按实际安装字体绘制；支持 body、axis、legend、title、note、panel_label。仅用于相应渲染器拥有的文本角色，不能保证任意 Unicode 字符的字体覆盖 |
| `strokes.axis_pt`、`strokes.series_pt` | 坐标轴线宽；系列线宽用于轨迹线、分类柱边框与分组柱边框，不应无差别改变网格、阈值、误差条帽或其他标记 |
| `palette.semantic_colors` | ink、muted、class_a 至 class_d、probe_1 至 probe_4；渲染器只使用自身需要的语义 |
| `palette.ramps` | 测试渲染器中的 signed、effect、count、density 色带 |
| `axes.tick_direction` | 带坐标轴的图支持 in、out、inout |
| `layout.axes_bounds`、`layout.legend_y` | 测试分组柱图绘图区 `[左, 下, 宽, 高]` 与图例锚点，按画布比例 |
| `axes.category_label_rotation`、`axes.category_label_wrap` | 测试分组柱图标签角度与换行字符数 |

空值表示沿用默认；重复JSON键、错拼字段、无效颜色、失配尺寸和不存在的字体会在绘图前报错。参考来源、偏离记录和模板中的部分布局参数由人工决定，不宣称自动继承；两个 `*-style-receipt.json` 文件列出有效设置、配置 SHA-256 和未消费的具体项目。合成回归仅负责验证接到配置后的实际效果，不能替代按不同论文的数据、版面和真实例图编写绘图代码。

[成图回归](../tests/test_configured_style.py) 检查 SVG 的实际字体、颜色和笔画，检查 PDF 宽高、字体、PNG 颜色像素，并比对配置变更前后 CSV 不变。测试不判定学术构图是否达标，不能把合成图当实测数据或模仿对象。真实成图以[科研绘图规范](figures.md)和目标参考图为准。
