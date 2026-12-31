# Literature Deep Reading · 文献精读

**最好的文献精读 Skills**，为需要读懂论文、核对数据和撰写综述的人设计。

把一篇论文读成两个文件：一份让你能回到原文核查每条关键结论，一份让你在写综述时迅速判断这篇论文能用在哪里。

A multilingual Codex skill for close reading of research papers. Trace claims back to the original PDF, separate observations from interpretations, and produce a concise review-ready evidence card.

## 它如何处理一条结论？

假设一篇论文报告了两组材料的电导率。只记下“A 比 B 更好”，下次引用时就很难判断测试条件是否可比。下面是**虚构示例，不是真实研究数据**：

> **[Authors' findings]** 氮气中 600 °C 保温 2 h，A、B 各 4 个样本。电导率均值分别为 8.1 和 6.3 S/m。来源：PDF p.5，§3.1，Table 2。
>
> **[Authors' interpretation]** 作者将差异归因于孔隙减少。来源：PDF p.6，§4。
>
> **[AI inference]** 两组电导率不同，但没有孔隙率测量，无法排除材料组成差异。
>
> **[Unverified]** 补充材料未提供，无法核实作者提到的其他温度下的变化趋势。

这样就能分清：什么是论文直接报告的数据，什么是作者提出的解释，什么还不能写成综述中的确定结论。

## 安装

将仓库克隆到个人 Codex 技能目录。下列命令适用于 PowerShell、macOS 和 Linux 的常用终端：

```sh
git clone https://github.com/sandrasants237-droid/literature-deep-reading.git "$HOME/.codex/skills/literature-deep-reading"
```

若已自定义 `CODEX_HOME`，将目标路径换成该目录下的 `skills/literature-deep-reading`。也可以[下载 ZIP](https://github.com/sandrasants237-droid/literature-deep-reading/archive/refs/heads/main.zip)，解压后将包含 [SKILL.md](SKILL.md) 的目录命名为 `literature-deep-reading`，放入技能目录。

## 开始精读

在 Codex 新会话中附上论文 PDF，有补充材料时一起提供。按需说明综述主题和输出语言。

```text
用 $literature-deep-reading 精读这篇英文论文，用中文输出。
我正在写材料耐久性综述，请区分实测结果与模拟预测，
重点核对温度、气氛、时间、样本量和误差，指出哪些结论不能外推。
```

```text
Use $literature-deep-reading to read the attached Chinese paper in English.
Check the key figures, negative results and alternative explanations.
Which claims can I cite in the methods comparison section of my review?
```

支持中文、英文及其他可读取的语言。原文标题、图表编号、变量和单位保留原貌。只有摘要或部分页面时，未核实的结论会标为 `Unverified`。

## 输出

默认每篇论文在工作区的 `literature-notes/<论文标识>/` 下生成两个文件：

| 文件 | 用途 |
| --- | --- |
| `deep-reading.md` | 还原问题与知识缺口、设计与结果、解释与边界、综述引用价值。关键结果记录条件、数据、单位及原文定位。 |
| `conclusion-card.md` | 一页速查：研究问题、1 至 3 条关键证据、首选图表与综述章节、最大局限和证据强度。 |

同一个证据编号贯穿两份文件。具体写法见[双文件规范](references/notes.md)，不同研究类型的核查重点见[研究设计核对表](references/designs.md)。

## 检查笔记

在本仓库根目录使用 Python 3.9 或更高版本运行，无需安装第三方库：

```sh
python scripts/check_pair.py "单篇笔记所在目录"
```

脚本检查结构、结论卡篇幅、证据编号，以及摘录是否与长笔记一致。**两份笔记一致，不代表它们和论文一致。** 正式引用前，请回到原始 PDF 复核条件、数值、单位与图表位置。
