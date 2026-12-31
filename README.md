# Academic Paper Workflow · 学术论文 Skill

**从选题、查文献和研究设计，到写作、绘图、独立审稿、选刊、返修与录用归档。** 一个 Skill 按任务加载对应模块，不要求一次跑完整个流程。项目最初是 `academic-figure-style`；科研绘图现为整个工作流中的一个模块。

A reader-first academic workflow for research design, evidence checks, manuscript writing, reproducible figures, simulated peer review, journal selection, revision, and archiving.

## 全局规范与分级模式

[分级模式总览](references/publication-profiles.md)：全局红线与交叉引用规范适用于所有模式；Nature/Science 主刊、SCI/SSCI 一至四区、中文核心、普刊、美赛各自校准。以目标期刊或赛事真实要求为依据，未讨论的分级细则不提前编造。

## 按任务开始

让支持 Agent Skills 的助手读取 [SKILL.md](SKILL.md)，保留 `agents/`、`references/` 的相对路径。文档模式只需 SKILL.md、agents/ 与 references/；运行证据预检时保留 scripts/；开发者运行测试时另保留 tests/ 和依赖。

> 使用 academic-paper-workflow 检查引言和主图。先指出同行第一次阅读在哪一处断线，再列要核的证据。只检查，不改稿。

| 你要做什么 | 从这里开始 |
|---|---|
| 阶段验收、定点回退、专家交接与分歧复核 | [阶段总控](references/stage-control.md) |
| 纯数学、工程技术、人工智能、自然、社会、人文或综述 | [七类研究路线](references/paper-routes.md) |
| 逐篇精读、提取知识或规划数据与代码共享 | [精读与共享](references/literature-and-sharing.md) |
| 统计设计、报告及文件哈希与 CSV 复算 | [统计分析](references/statistical-analysis.md) · [机器预检](references/quality-automation.md) |
| 判断题目值不值得做、梳理文献、设计研究 | [学术全周期](references/research-lifecycle.md) |
| 核对数据、统计、推导和引用 | [证据核验](references/evidence.md) |
| 写标题、摘要、正文或结论 | [写作与语言](references/writing.md) |
| 画图、继承例图、检查实际成图 | [科研绘图](references/figures.md) · [例图继承](references/figure-style-inheritance.md) |
| 冷读、模拟编辑初筛、独立审稿 | [独立审稿](references/review.md) · [编辑初筛](references/editorial-screen.md) |
| 按范围、预算、收录和速度排序期刊 | [期刊选择](references/journal-selection.md) |
| 准备投稿包、逐条返修或诊断拒稿 | [投稿与返修](references/research-lifecycle.md#p1期刊决策与正式反馈) · [投稿包](references/research-lifecycle.md#p2投稿包和录用反馈) · [真实反馈校准](references/external-review-calibration.md) |
| 检查 Word/PDF，区分当前稿、历史轮次和实际投稿件 | [手稿排版](references/format.md) · [项目与投稿归档](references/project-management.md) |

## 美赛图形风格图谱

[001–150 编号 PDF、源代码与可检索索引](mcm-figure-atlas-001-150/README.md)：图号、PDF书签、Python入口一一对应，Agent 可直接匿名下载。素材提供者确认有权再分发；第三方原素材的权属与本仓 MIT 自有代码区分，见[图谱权属说明](mcm-figure-atlas-001-150/RIGHTS.md)。仅用于绘图参考，示意数据不作科研证据。

## 本地质量预检

[用法和验收边界](references/quality-automation.md)：用 Python 标准库核对证据清单、SHA-256 和声明的 CSV 比对。只检查已有文件和简单派生量，不运行用户脚本，不替代专业复核。

机制启发：[SCI-Skills](https://github.com/DT-wanf/SCI-Skills/tree/dbb59f586d9d9763813a1884b4dbdc77916abb43)（上游 Apache-2.0）。本仓的七类路线、验收规则和 Python 检查器独立编写，未引入上游代码或依赖；本仓 MIT 不变。

## 写作、审稿和选刊用三套标准

- **写作**：以读者为中心，要求准确、逻辑、清晰、凝练、自然。
- **审稿**：学术价值、原创性、正确性、可信性、完整性、可读性、适配性。正式整稿交付前先做信息隔离冷读。18 条论文红线优先于分数；[八维评分](references/quality.md)只用于完成度，不推算分区、录用率或真实编辑决定。
- **选刊**：先核预算、收录、合规与重大出版风险，再比较近期同题、同稿型论文。核清首次决定与录用时间的区别，以及所选出版路线的实际费用。匹配优先于分区；候选按顺序安排，不一稿多投。

凑不齐的证据和不能核实的信息要标明。准备稿件、内部审稿和归档都不等于获得投稿授权。正式投稿历史保存实际提交件、期刊决定和往来邮件，与内部模拟审稿分开。

## 质量检查（开发者）

[绘图配置](references/configured-rendering.md) · [配置模板](references/figure-style-template.json) · [科研绘图规范](references/figures.md)

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

测试目录内的合成数据与图形只用于验证程序逻辑、配置生效及输出可读，不是论文范图或风格依据。脚本只检查所覆盖的技术条件，不保证实际稿件质量；按目标期刊/美赛模式、真实数据和认可参考图另行制图、逐页验收。可选的 `scripts/line_text_audit.py` 只提示部分 SVG 线字接触，不替代真实 PDF 校样（需 Inkscape）。

[MIT 许可证](LICENSE)。公开仓库包含通用指南、自有代码、必要的合成测试夹具及经提供者授权再分发的绘图参考图谱；第三方原素材权属单独标注，不含私有稿件、研究数据或期刊往来邮件。
