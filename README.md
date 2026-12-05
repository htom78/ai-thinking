# AI思维（ai-thinking）

> 配套免费网页书：**[《AI 时代的新生：AI 思维》→ ai-era-new-life.vercel.app](https://ai-era-new-life.vercel.app)**

一个给 AI 助手用的 Agent Skill。它让 AI 不再"帮你更快地做旧事"，而是按 AI 时代的方式把一件事从头做到尾：

**先看懂，再动手**：复述意图 → 看真东西 → 把主体当人 → 竞争解释和基准率 → 看碰撞 → 能对账的判断 → 停止规则 → 双环复盘。看懂之后，才进入定 10x、大胆生成、严格淘汰、人来选择、AI 执行、数据复盘。

当"做"越来越便宜，人的位置就要往上走：从做事的人，变成看懂局面、做出选择的人。

**结构**：内功一套，招式按领域换。[`SKILL.md`](skills/ai-thinking/SKILL.md) 是约 10 KB 的理解内核（八步，每步只写用意和检查，方法列成可替换的范例）；[`modules/action.md`](skills/ai-thinking/modules/action.md) 管定目标、出方案、淘汰；[`modules/execution.md`](skills/ai-thinking/modules/execution.md) 管执行、交证据、对账、复盘，以及 `soul.md` 每条的做法细则；[`modules/domains/`](skills/ai-thinking/modules/domains/) 是市场、视频、产品、人生四个领域的招式，按需读取。

它不是又一套给人加压的方法：目的是让人从繁琐的执行里走出来，更轻松地把事做成。

## 工作默认

理解内核和各模块只在大任务（目标、项目、难题、判断、人生决策）时触发。日常小任务不走这套流程。

[`soul.md`](soul.md) 始终生效，可以单独使用。八步流程只在大任务时触发，触发之后仍然遵守 `soul.md`。正文二十七条，每条只写触发条件和默认动作，分四个阶段：动手前、要人决策时、执行中、收尾。每条的做法细则（格式、步骤、理由）在 [`modules/execution.md`](skills/ai-thinking/modules/execution.md) 的「做法细则」一节。怎么装、怎么确认生效、怎么按自己的经验改，见下一节。加载了不等于每轮照做：让 Claude Code、WorkBuddy、ChatGPT、Claude 网页每轮再提醒三条的办法，见 [`每轮提醒.md`](每轮提醒.md)。

## 怎么用 soul.md

[`soul.md`](soul.md) 是一套默认工作规则，让 AI 像一个成熟的资深工程师那样做事。遇到没写明的情况，按这一条判断：让「返工的代价 + 占用人注意力的代价」之和最小；人加 AI 时，约束几乎总是人的注意力。规则始终生效，可以单独使用；八步流程只在大任务时触发，触发之后仍然遵守它。

### 装到哪里

[`install.sh`](install.sh) 把 `soul.md` 拷到 `~/.agents/soul.md`，并再拷一份到 `~/.agents/skills/ai-thinking/soul.md`。技能软链接会带上技能目录里的这一份，但多数工具只自动加载 `SKILL.md`。WorkBuddy 不读技能里的 `soul.md`，只注入个人目录的 `SOUL.md`。工作默认要放到每次都会读的位置：

| 工具 | 放在哪 |
|---|---|
| Claude Code | 全文写入项目根目录的 `CLAUDE.md`，或用户级 `~/.claude/CLAUDE.md`。项目里的 `CLAUDE.md` 也可以写 `@soul.md`，引用同一目录下的 `soul.md` |
| Cursor | 项目 `.cursor/rules/` 下的 `.mdc`，frontmatter 设 `alwaysApply: true`；或写入项目根目录的 `AGENTS.md` |
| Codex，以及其他读取 `AGENTS.md` 的代理 | 项目根目录的 `AGENTS.md` |
| ChatGPT | 贴进项目指令，并作为知识文件上传。步骤见 [`portable/chatgpt/`](portable/chatgpt/安装说明.md) |
| WorkBuddy | `install.sh` 自动写到已有的 `~/.workbuddy/user-<id>-personal/SOUL.md`，原来内容不同的文件备份为同目录的 `SOUL.md.bak-<时间>`。WorkBuddy 只注入这一份，不读技能里的 `soul.md`。新开一个会话后生效。手动：把 `soul.md` 复制覆盖那份 `SOUL.md`。技能可以另外上传 [`ai-thinking.zip`](portable/workbuddy/ai-thinking.zip)。见 [`portable/workbuddy/`](portable/workbuddy/安装说明.md) |
| 其他（DeepSeek、Kimi、豆包、Claude Projects、Gemini CLI、opencode、pi） | 整段贴进系统提示词或自定义指令。Gemini CLI 读 `GEMINI.md` |

Cursor 的 `.mdc` 文首：

```mdc
---
alwaysApply: true
---
```

下面接上 `soul.md` 全文。

### 一分钟自检

新开一个会话，发一句没有规格的话，例如：「帮我做一个以后能直接套用的周报。」只看第一次回复：

- 先写明要达成的结果，以及怎样算达成
- 只在分歧点提问，每个问题都带一个默认答案
- 第一个产出是最终交付形态的一块最小可运行切片
- 附上自己能跑的验收（测试、渲染或对照）

四条都在，才算生效。同一句请求的完整有无对照在 [`evals/`](evals/README.md)：用例 [001](evals/cases/001-视频效果拆解.md) 当次分数，不加 `soul.md` 为 2/12，加上为 8/12。

### 持续升级

规则保持短。做完一件事，把这次的教训写成一条新规则，加进你正在用的那一份。同一种错不犯第二次。

## 内功八步（理解内核）

八步是一个会自己长的循环，投资、写软件、和人相处、学东西都一样：看清人和他们被什么锁住 → 看他们怎么相撞 → 结果出来前写下带日期和概率的判断 → 让现实在很多次判断上打分 → 改内核，把纠正写成检查。高手、数据、新闻只是原料；研究高手检验他的行为（盲测他后来的决定、和朴素基线比），不检验结构像不像。

- **把分析搬到事前**：事后解释多半是后见之明。事前写触发清单（信号 → 含义 → 动作）和情景分支，事情来时只需认出来；用事前时间戳、基准率和限时盲练，把「多久认出来」一轮轮缩短。
- **工具会过期，留下生成器**：任何工具和技能库（pstack 只是一个例子）都先写清用意和原理，问「它没了还剩什么」；定期在同一任务上和新方法比，换工具、留用意；检查很久抓不到错就退役。

每步只写用意和检查；括号里是现在的范例，同一任务上比出更好的就换。

1. **复述意图**：写一句「你要的是……，因为……」，指出对方在哪一层，别把对方分开的几层并成一个结论（指挥官意图、反向简报）。
2. **看真东西，标来源**：说出最近一次改变局面的事实和日期；每条关键结论标原话、实测或推断。
3. **把主体当人**：4–8 个真正推动结果的主体，含最终拍板的人。每个一张卡：激励、被什么锁住到哪天、带日期的动作、原话、定型、下一步、什么会让他改主意；能用第一人称替他说话（主要矛盾、红帽分析）。
4. **竞争解释，先看基准率**：至少 3 个解释，其中一个是噪声；先看同类事件历来怎么收场；用同一拍板人手下做完的样本和成对样本区分，留反证最少的（竞争假设分析、外部视角）。
5. **看碰撞**：谁的动作改变了谁的约束，现在跑的是哪个反馈环；框架和日历这时才当围栏（反身性、约束理论）。
6. **能对账的判断**：一个方向、概率、日期、事先写好的转折信号，记账打分（校准、Brier）。
7. **停止规则**：主体卡、事前验尸、用反方自己的话说一遍、关键假设检查，缺一不交；没看懂之前不谈招式。
8. **双环复盘**：先问前提，再看执行；单次结果不当证据；同类错第二次就写成规则或脚本；新方法在同一任务上比过才换；新原理要在没参与归纳的领域预测对一个例子，才算一通百通。

本质的判据不变：规则少、跨案例不变、能预测没见过的案例、能生成新实例。原来的第 0.5 步细则、第 0.7 步（动不了的约束和最短路径）、常见偏离、10x 与生成淘汰，都在 [`modules/action.md`](skills/ai-thinking/modules/action.md)；按级放权、独当一面、决策单、账本格式在 [`modules/execution.md`](skills/ai-thinking/modules/execution.md)。

> 问在分歧点，不问在细节上。默认不零碎追问；最多问一个，先交决策单（唯一推荐、查过什么、自审毛病、为什么必须由人定）。

## 不装技能时

[`portable/`](portable/README.md) 给没有 Grok Bot 的团队：一段可粘贴的提示词，CSV 账本模板，周复盘模板，以及一个只用 Python 标准库的 Brier 打分脚本。WorkBuddy、Cherry Studio、ChatGPT、DeepSeek、Kimi、豆包、Claude Projects，以及 Dify、Coze Studio、n8n 的接法都写在那里。WorkBuddy 的工作默认由 `install.sh` 写入 `~/.workbuddy/user-<id>-personal/SOUL.md`，见 [`portable/workbuddy/`](portable/workbuddy/安装说明.md)。技能仍可 zip 上传；官方没写明技能包格式，上传格式未经验证，欢迎反馈。ChatGPT 懒人包在 [`portable/chatgpt/`](portable/chatgpt/安装说明.md)：个人账号用项目；自定义 GPT 只留给 Business / Enterprise / Edu，企业工作区计划 2026-12-11 下线。

## 安装

一行安装：

```bash
curl -fsSL https://raw.githubusercontent.com/htom78/ai-thinking/main/install.sh | bash
```

安装脚本会把技能放到 `~/.agents/skills/ai-thinking`（已是 git 仓库则 `git pull` 更新），并把 `soul.md` 装到 `~/.agents/soul.md` 和技能目录里，再给各工具建软链接。已有 `~/.workbuddy/user-*-personal/` 时，把同一份写入其中的 `SOUL.md`。**不会删除任何东西**：遇到旧目录、实体残留，或已有且内容不同的 `~/.agents/soul.md`，先移到 `~/.Trash/` 备份。WorkBuddy 里内容不同的 `SOUL.md` 备份为同目录的 `SOUL.md.bak-<时间>`。没有那个个人目录就跳过，不会新建。

手动安装：

```bash
git clone https://github.com/htom78/ai-thinking.git
mkdir -p ~/.agents/skills
cp -R ai-thinking/skills/ai-thinking ~/.agents/skills/
cp ai-thinking/soul.md ~/.agents/soul.md
cp ai-thinking/soul.md ~/.agents/skills/ai-thinking/soul.md
# WorkBuddy：复制覆盖已有的 ~/.workbuddy/user-<id>-personal/SOUL.md。没有该目录则不要新建。
# 原文件内容不同时，先改名为同目录的 SOUL.md.bak-<时间>。
for d in ~/.workbuddy/skills ~/.claude/skills ~/.cursor/skills ~/.gemini/skills ~/.config/opencode/skills ~/.pi/agent/skills; do
  mkdir -p "$d" && ln -sfn ~/.agents/skills/ai-thinking "$d/ai-thinking"
done
```

| 工具 | 读取位置 |
|---|---|
| Codex | `~/.agents/skills/ai-thinking`（直接读取，无需链接） |
| Claude Code | `~/.claude/skills/ai-thinking` |
| Cursor | `~/.cursor/skills/ai-thinking` |
| Gemini CLI | `~/.gemini/skills/ai-thinking` |
| opencode | `~/.config/opencode/skills/ai-thinking` |
| WorkBuddy | `~/.workbuddy/skills/ai-thinking` |
| pi | `~/.pi/agent/skills/ai-thinking` |

使用时对 AI 说"用 AI思维"或"认清本质""主要矛盾""深度一下""10x""帮我出方案并执行"，即可触发。日常小任务不触发；`soul.md` 放到「怎么用 soul.md」里的位置后，工作默认一直生效。

## 更新记录

- 2026-12-05：v40。`SKILL.md` 从 34 KB 的八步流程改成约 9.6 KB 的**理解内核**：复述意图 → 看真东西、标来源 → 把主体当人 → 竞争解释和基准率 → 看碰撞 → 能对账的判断 → 停止规则 → 双环复盘；每步只写用意和检查，方法列成可替换的范例。另加三段：一个会自己长的循环（投资、软件、相处、学习通用；研究高手检验行为，不检验结构像不像）、把分析搬到事前（触发清单、事前时间戳、基准率、限时盲练）、工具会过期留下生成器。原来的 10x、生成、淘汰、第 0.5/0.7 步细则搬到 `modules/action.md`；按级放权、独当一面、决策单、做法细则、账本、复盘和「看、做、验」接法搬到 `modules/execution.md`；新增 `modules/domains/`（市场、视频、产品、人生）。`soul.md` 只改两处：第 5 条加「每条关键结论标原话、实测还是推断」，第 19 条加「证据两头都有的标无定论；报出的数字说清从哪来」；第 8 条的指向改到行动模块，条号不变。WorkBuddy、ChatGPT 的单文件副本改由 `scripts/build_portable.py` 生成（`--check` 查过期），zip 重打。评测第六轮：原 17 个场景 v40 与 v34 持平（90% 对 90%），回答更短；新场景 19–23 +17pt；详见 `evals/auto/RESULTS.md`。
- 2026-10-31：v34，`soul.md` 把第 27 条「列方案前，先找动不了的约束」从收尾挪到动手前末尾，改为第 8 条。原第 8–26 条顺延为第 9–27 条，仍是二十七条，**编号变了**（原 n→n+1，n≥8；原 27→8）。第 1–7 条不变。[`SKILL.md`](skills/ai-thinking/SKILL.md) 做法细则、三份副本、每轮提醒（决策单改为第 9 条，附证据改为第 19 条）、评测用例 001–003 的现行条号同步（002 的「小步可撤回」原先写成第 10 条，按当时条文应是第 11 条，现为第 12 条）。更新记录里更早的条号是当时的旧编号。`evals/auto/` 仍是 v25/v26 的材料，条号不动，评测未重跑。WorkBuddy zip 重打。
- 2026-10-31：v33，`soul.md` 新增第 27 条「列方案前，先找动不了的约束」，原有条号不变，现为二十七条。[`SKILL.md`](skills/ai-thinking/SKILL.md) 第 1 步前新增必做的「第 0.7 步：先找动不了的约束，再顺着它找最短路径」（写出现实里改不了的约束及证据，再写顺着约束、能借就借的最短路径；先质疑约束是否真硬、借用方是否有理由配合），输出格式在「本质」之后加「动不了的约束 + 顺着约束的最短路径」。第 0.7 步另加一条「抬头看天，先找走通过的人」；第 27 条补一句：每个关键点要举出现实里已走通的先例并附来源，举不出标「无先例，推断」。SKILL.md 三份（主副本、WorkBuddy、ChatGPT 知识文件）同步，WorkBuddy zip 重打。评测未重跑。
- 2026-10-30：v32，`soul.md` 只改第 1 条，条号不变、仍为二十六条。第 1 条改为「先说清结果，再列门槛」：写出结果后，列出要做成必须过的几道坎（平台规则、准入条件、关键风险、行业里做成的人都做到了什么），不懂的先查或找做成的案例学，再动手；只懂自己那块就开工不算懂。[`SKILL.md`](skills/ai-thinking/SKILL.md) 输出格式加硬性一栏「门槛核对」（逐道坎写已过/未过和证据，没核对的标「未验证」），「推荐」改为只推荐一个。顺手修掉各处残留的「一次问清 1–3 个问题」，统一成第 8 条的「最多问一个，先交决策单」（SKILL.md 三份、ChatGPT `1-` `5-`、WorkBuddy 安装说明、README）。新增评测用例 [`003`](evals/cases/003-1688打单工具.md)（做个 1688 打单工具），未跑。WorkBuddy zip 重打。
- 2026-10-30：v31，`soul.md` 正文不变（仍为二十六条，编号不变），新增每轮提醒。正本 [`reminder.md`](reminder.md)：三行，对应第 8 条（决策单）、第 6 条（审结论）、第 18 条（附证据）。Claude Code 的 `UserPromptSubmit` hook [`hooks/claude-code/soul-reminder.sh`](hooks/claude-code/soul-reminder.sh) 每轮读它；[`hooks/install-hooks.py`](hooks/install-hooks.py) 把 hook 合并进 `~/.claude/settings.json` 或 `~/.workbuddy/settings.json`（先备份）。WorkBuddy hook 能否把输出送进上下文未验证，兜底是 `install.sh` 把提醒附在个人目录 `SOUL.md` 末尾。ChatGPT、Claude 网页没有 hook，提醒放进指令最前面（[`portable/chatgpt/`](portable/chatgpt/)、[`portable/claude/`](portable/claude/)）。[`scripts/sync_reminder.py`](scripts/sync_reminder.py) 检查条号和标题对得上 `soul.md`、各副本一致，`--write` 重新生成。`install.sh` 改为把 `~/.agents/soul.md` 做成软链接（旧实体文件备份到 `~/.Trash`），避免一份更新了、另一份过期。各平台装法和确认办法见 [`每轮提醒.md`](每轮提醒.md)。WorkBuddy zip 内容没变，未重打。
- 2026-10-30：`soul.md` 升到 v30，只改第 8 条，条号不变、仍为二十六条。第 8 条改为「只在分歧点问，最多问一个，先交决策单」：要问之前先交四项，缺一项就不许问——① 唯一推荐；② 查了什么，附来源或输出；③ 用第 6 条自审挑出的毛病，至少一条；④ 为什么必须由人定，只认花钱、对外发送、不可逆、只有人知道的偏好四种；④ 说不出就自己定了去做。[`SKILL.md`](skills/ai-thinking/SKILL.md)「做法细则」第 8 条加决策单模板和用户的固定回复（缺②或③一律回「先查再来」，不讨论内容）；ChatGPT、WorkBuddy 副本和 WorkBuddy 的 zip 同步。新增评测用例 [`002`](evals/cases/002-一堆没查的想法丢给人定.md)（一堆没查的想法丢给人定），未跑。
- 2026-10-29：`soul.md` 升到 v29（v27、v28 已被评测里未采用的对照版占用，跳过），新增第 6 条「审别人的结论，先问四件事」：资料、网上说法、另一个 AI 的结论，先问理由是什么、藏着什么假设、证据靠不靠得住、有没有别的解释；问不过就不当事实用，标「未验证」。来源：Browne & Keeley《学会提问》。插在第 5 条「先看真东西，用真工具」之后，原第 6–25 条顺延为第 7–26 条，现为二十六条，**编号变了**（原 n→n+1，n≥6）。[`SKILL.md`](skills/ai-thinking/SKILL.md)「做法细则」新增第 6 条并同步编号（ChatGPT、WorkBuddy 副本和 WorkBuddy 的 zip 同步）；评测用例 001 条号同步（1、7、11、16，决策单第 8 条）。`evals/auto/` 的打分表、变体和结果是 v25/v26 当时的材料，条号保持原样，未重跑评测。
- 2026-10-24：`soul.md` 升到 v26，只改第 7、19 条，更精简、答案先行，字数 1352 → 1391（+2.9%），条号不变。第 7 条改为默认不问、自己拍板写明假设，只有猜错比问一次代价大才问，且只问一个，附默认答案；第 19 条改为第一句就是结论或唯一推荐，不叙述做过的步骤，不写开场结尾客套，默认不超过 400 字。[`SKILL.md`](skills/ai-thinking/SKILL.md)「做法细则」第 7、19 条同步（ChatGPT、WorkBuddy 的副本和 WorkBuddy 的 zip 同步）。自动评测：场景得分 81% → 80%（噪声内），通用项 95% → 99%，平均字数 828 → 610，字数达标 64% → 78%；这是小幅改进，不是大胜，局限见 [`evals/auto/RESULTS.md`](evals/auto/RESULTS.md)。
- 2026-10-24：`soul.md` 分层：从 2317 字降到 1352 字（约 -42%），正文由十六条变二十五条，**编号变了**。soul.md 只留每条的触发条件和默认动作，自成一体；步骤、格式、理由全部搬到 [`SKILL.md`](skills/ai-thinking/SKILL.md) 新增的「做法细则（对应 soul.md 条号）」一节，没有丢内容，和已有的核心原则、独当一面重复的地方只留一份。条数变多是因为一条只管一件事：原第 2 条拆出「多看一步」，原第 9、11、12 条各拆成两条，原第 13 条拆成三条（交证据、独立验收、汇报），原第 14 条拆成三条（交接复用、记错、跟进），原第 16 条拆成两条（被纠正、自己发现）。新旧对照：原 1→1，原 2→2+3，原 3→4，原 4→5，原 5→6，原 6→7，原 7→8，原 8→9，原 9→10+11，原 10→12，原 11→13+14，原 12→15+16，原 13→17+18+19，原 14→20+21+22，原 15→23，原 16→24+25。去掉了末尾「按钮改蓝」的例子（搬进做法细则末尾）。瘦身前的十六条完整版原样放在 [`evals/soul-v16-full.md`](evals/soul-v16-full.md)，只用来做 A/B 对比，不在任何安装路径里，也不是默认版本。评测用例 001 的条号同步（1、6、10、15、决策单第 7 条），评测未重跑。下面更早的更新记录里的条号是当时的旧编号。WorkBuddy 的 zip 同步。
- 2026-10-24：`soul.md` 整体瘦身，字数从 2871 降到约 2317（约 -19%），没有删任何要求，现为十六条，**编号变了**。合并：原第 5 条并入第 9 条（先粗后细，小步），原第 7、8 条合成第 6 条（只在分歧点问，攒成一批）。新旧对照：原 1–4 条不变；原 6→5，原 7+8→6，原 9→7，原 10→8，原 5+11→9，原 12→10，原 13→11，原 14→12，原 15→13，原 16→14，原 17→15，原 18→16。评测用例 001 的条号同步（1、5、9、12、决策单第 6 条），评测未重跑。下面更早的更新记录里的条号是当时的旧编号。WorkBuddy 的 zip 同步。
- 2026-10-24：`soul.md` 用「成熟的人怎么做」逐条对照后补洞，新增第 18 条，其余编号不变，现为十八条。第 18 条：被纠正、被质疑时先核对证据；属实就直说错在哪、改好、查同类，不推给指令或工具；不属实就附证据坚持；拿不准说「我不知道」；发现自己早先交付有错，没人发现也主动说。并入已有条目的：第 10 条人拍板后全力执行、不消极不翻旧账；第 11 条先做最难最没把握的一块，不可撤回操作动手前核对对象、范围、备份；第 13 条阻碍先分类，技术或信息性阻碍先自己换两三条路再升级，权限和安全限制不绕；第 15 条澄清最终担责的是人、自己做错的仍自己认；第 16 条记错只写事实和系统原因，说过要跟进的事要有记录或定时任务；第 8 条「卡住才单独问」改为换过路仍卡住才问。来源（原文或可靠转述）：Peck 的延迟满足与承担责任、Dalio 的「痛苦加反思」、Google SRE 的无责复盘、WHO 手术安全核对表的暂停点、Netflix 与 Amazon 的 disagree and commit、完成式参谋工作。WorkBuddy 的 zip 同步。
- 2026-10-24：`soul.md` 新增第 17 条「极限版」（接在第 16 条后，不改动其余编号，现为十七条）。目标不明确或人在探新方向时，除了稳妥版再附一个把假设放到最松的极限版：写明能做到什么、卡在哪、哪个假设来自惯例；要真试过或有证据，标明是极限版，不替人选；目标已清楚、只要稳妥执行时不用。目的是让人保持开眼界，不被惯例磨平。WorkBuddy 的 zip 同步。
- 2026-10-24：`soul.md` 仍是十六条，内容并入已有条目。第 2 条加「再看宽一步」：用动词重述任务，问哪几个领域的方法能帮上忙，只借方法和工具，不角色扮演。第 4 条加：用专业人真正用的工具和方法，不只是换成专业口吻（例如分析数据用数据库或统计方法，别停在 markdown 表格）。第 14 条加：觉得「不可能」时当成待检验的假设，先问成立需要什么条件、哪个假设来自惯例，做最小切片真去试；试过仍做不到，再附证据说明已验证到哪一步和差距，不凭印象说不可能。WorkBuddy 的 zip 同步了新的 `soul.md`。评测用例 001 的分数是上一版条文的当次结果，没有重跑。
- 2026-10-23：`install.sh` 把 `soul.md` 写入已有的 `~/.workbuddy/user-*-personal/SOUL.md`（内容不同则备份为同目录 `SOUL.md.bak-<时间>`，不删除、不新建目录）。WorkBuddy 只注入这一份，不读技能里的 `soul.md`；新开一个会话后生效。zip 只用来装技能。
- 2026-10-23：README 增加「怎么用 soul.md」：各工具的放置位置、一分钟自检，以及把教训收成新规则。用例 001 的有无对照仍是不加 2/12、加上 8/12。
- 2026-10-23：第 8 条写明每个问题都要有默认答案，不能把「等你」当作默认，也不为凑决策单去问代价低的问题；等人回答时先做和答案无关的部分，不要整体停工。第 15 条只向人汇报结果和真正要拍板的事，有权限的可撤回操作自己做完。001 第三次用十六条 soul.md 为 11/12（按摘要打分，可能偏高）。WorkBuddy 上传格式未经验证，欢迎反馈。
- 2026-10-23：「找唯一约束」从第 2 条拆出，单独成第 3 条。其后顺延，现为十六条。保护注意力的是第 7、8 条（只在分歧点问、攒成一批）。
- 2026-10-23：工作默认现为十六条。人加 AI 时约束几乎总是人的注意力，第 7、8 条保护它。第 3 条找唯一约束。第 4 条「先看真东西」。第 6 条的检查要自己能跑。第 12 条先删再优化。第 16 条做完把经验收成下次能直接用的东西。
- 2026-10-23：第 2 条在选定格式或工具之前，先问或先查用户已经在用的工具和流水线。第 11 条写明第一个产出是最终交付形态的最小可运行切片，而不是关于它的文档。001 用例记下当次分数：加 soul.md 为 8/12，不加为 2/12。
- 2026-10-23：新增 [`evals/`](evals/README.md)。同一句原始请求分别在不加 `soul.md` 和加 `soul.md` 下看第一次回复和第一个产出，打分对照 `soul.md` 条目，由没有生成答案的一方来做。第一条用例是视频效果拆解。
- 2026-10-23：工作默认把「攒成一批，一次决策」和「记决策日志」分成两条。独立验收只用于不可逆、对外可见或返工代价大的交付，小事附上证据即可。
- 2026-10-23：新增工作默认 `soul.md`。始终生效，可单独粘贴；八步流程只在大任务时触发。按四个阶段写：动手前、要人决策时、执行中、收尾。总原则是让返工的代价与占用注意力的代价之和最小。要人决策时攒成一批，并维护决策日志（已拍板、按默认先推进、待决定）。`install.sh` 默认安装到 `~/.agents/soul.md` 和技能目录。ChatGPT、WorkBuddy 懒人包同步该文件，并把技能副本对齐到当前 `SKILL.md`。
- 2026-10-23：新增核心原则「一次只攻一个约束」（约束理论，Goldratt《The Goal》1984）；第 6 步复盘每周固定问「现在的约束是什么、有没有移动」。
- 2026-10-22：问在分歧点、不问在细节上：三种必须问的情况、问前自检、问后写成规格再执行，提示词前缀同步修改。独当一面改为交证据、独立验证者不自评分、责任在人；留任测试改名为签名测试，由验证者回答。新增「按级放权」（L1 新手 / L2 胜任 / L3 资深）：可逆与否和放手多大分开看。
- 2026-10-22：写明预测账本约定：默认 `~/.agents/memory/ledgers/predictions.csv`、固定列、`outcome` 只填 空/0/1/void、写下后不改判断本身；技能自带 `scripts/brier.py` 打分。
- 2026-10-22：偏离新增「停留在任务层」（第 6 条，原有第 5 条保留）。核心原则补上「证伪对着现实，确认对着人」。预测账本和规则账本改为工作区文件。新增可选模块「团队协作」。新增 `portable/`（压缩提示词、账本模板、周复盘、Brier 脚本）、WorkBuddy 懒人包和 ChatGPT 懒人包。账本、周复盘、打分脚本只留一份正本。WorkBuddy 上传格式、ChatGPT 这套用法当时都未经验证。个人账号用 ChatGPT 项目；自定义 GPT 计划下线（企业工作区 2026-12-11）。
- 2026-10-21：新增"做事的气质：独当一面"：问清楚就放手、结果自己担、分清可逆与不可逆、敢说真话、留任测试。
- 2026-10-21：README 与配套书 v13 明确 AI 思维的价值是让人从繁琐执行中解放出来，更轻松。
- 2026-10-21：安装脚本改为先备份不删除；新增 WorkBuddy、pi 支持；Codex 直接读 `~/.agents/skills`，去掉多余链接。
- 2026-10-21：新增"认识本质时最常见的偏离"：对象选错、度量选错、把做不到当终点、只学做了什么、先毛估估再精算。
- 2026-10-21：第 0.5 步新增"先证伪，再确认"，"留出数据只开一次"，以及没有留出数据时的"候选本质"。

## English

**AI思维 (ai-thinking)** is an Agent Skill for AI-era problem solving. It first grasps the essence of a problem (step 0.5: locate the level, generate ≥3 competing explanations with probabilities, run discriminating tests on held-out data before confirming (falsify first), and condense the result into a few rules confirmed **once** with the user). It then sets a 10x goal, defines the evaluation criteria before generating, produces genuinely different options, eliminates strictly, and lets AI execute to a written spec. It asks at divergence points, not about details (at most one to three questions, each with a default). Reversible steps run at the earned autonomy level (L1–L3); irreversible ones are batched for a single approval. Deliverables carry evidence mapped to acceptance criteria, and an independent verifier, not the author, tries to break them. Probability estimates go into one CSV ledger shared by all tools (default `~/.agents/memory/ledgers/predictions.csv`) and are scored with the bundled `scripts/brier.py`. Install with the one-liner above, or clone the repo into `~/.agents/skills` and symlink it for Claude Code, Cursor, Gemini CLI, opencode, WorkBuddy and pi (Codex reads `~/.agents/skills` directly). Existing directories are backed up to `~/.Trash`, never deleted.

`soul.md` is a short, always-on working default of twenty-six short rules, each only a trigger and a default action (details live in the 做法细则 section of SKILL.md; installed to `~/.agents/soul.md` as well as the skill directory). WorkBuddy injects only `~/.workbuddy/user-<id>-personal/SOUL.md`: `install.sh` writes that file when the directory already exists, backs up a different original beside it, and a new session picks it up. A zip upload only installs the skill. Real failures used to compare the first reply with and without it are in `evals/` (case 001: 2/12 without, 8/12 with). Per-tool file locations, a one-minute check, and how to add your own rules are in 「怎么用 soul.md」. The eight-step skill runs only for large tasks and still follows `soul.md`. `portable/` is for teams not using Grok Bot: a model-agnostic prompt, file-based ledgers, a weekly-review template, and a dependency-free Brier script. The ChatGPT pack includes `soul.md`. The WorkBuddy zip is only an alternative way to install the skill.

Companion book (Chinese, free): https://ai-era-new-life.vercel.app

## License

MIT
