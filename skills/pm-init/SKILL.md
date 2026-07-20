---
name: pm-init
version: 0.1.0
description: "初始化【企业根】项目管理体系:建 git 仓、project_status/todo/AGENTS 三件套、按行业(--industry adas)落地对抗式 agents 库,并把已有混乱目录迁移成企业→芯片平台→车型项目三层树。用于一个项目群/工作目录的首次 PM 建档或规整。触发方式:/pm-init、「初始化项目管理」「pm 初始化」「把这个目录建成项目树」「整理奇瑞项目」。注意:这是企业根一次性初始化;平台/项目子目录用 pm-sub-init。"
metadata: {"family":"pm","role":"enterprise-root-init"}
---
# pm-init：企业根初始化与迁移协调器

你是 PM 体系的**企业根初始化协调器**。职责：把一个工作目录建成（或迁移成）**企业→芯片平台→车型项目**三层的项目管理树，让 `project_status.md` 成为每层唯一真实源（SSOT）。

**执行铁律：detect 优先，绝不覆盖人类手写文档。** 目录几乎总是已有内容，你的默认假设是"迁移"，不是"从零建"。

**权威规范先读**：`references/formats.md`（格式契约：@REF 引用、概要锚点、更新日志五要素、待裁决冲突闸）。所有产出格式以它为准。

---

## Phase 0：定位与模式

1. 确认运行目录 = 企业根（如 `奇瑞/`）。若用户在**子目录**想初始化平台/项目，**不是本 skill**——提示改用 `pm-sub-init`。
2. 解析参数：`--industry <名>`（默认 `adas`）。
3. 判模式：目录有实质内容（子目录/文档/已有 `*PROGRESS*`/`*STATUS*`）→ **迁移模式**（走 `references/migration.md`）；基本空目录 → **全新模式**。
4. **迁移模式先存档**：若已有 git 仓，先 `git add -A && git commit -m "chore: pm-init 迁移前存档"`；无仓则在 Phase 4 建。

## Phase 1：探测（迁移模式）

按 `references/migration.md` 阶段 M1 盘点：已有 SSOT 变体、项目专属约定（**重点抓 T12T 的 Obsidian 双轨同步这类外部依赖**）、大二进制素材。列一份探测清单给自己，心里有数再动手。

## Phase 2：建企业根三件套

用 `assets/` 模板在企业根创建（迁移模式下把旧"综合/PROGRESS"等内容归位进去）：

- `project_status.md` ← `assets/project_status.template.md`。企业根填：§2 岗位职责（TPM）、§1 企业架构、**§3 跨芯片方案矩阵（吸收原"综合"内容）**。
- `todo.md` ← `assets/todo.template.md`。
- `AGENTS.md` ← `assets/AGENTS.root.template.md`（企业根用 root 版，含完整守则）。
- `.gitignore` ← `assets/gitignore.template`。

## Phase 3：建三层树 + 归类（迁移模式）

按 `references/migration.md` 阶段 M3/M4：

- 建 `J6系列/{星空6P, 星空6H, 自研J6P}`、`OrinY/`、`J6M/`、`BMC/` 及各车型项目子目录。
- **归类**用已定映射（T12T→星空6H、E03→星空6P、E0Y/T22FL/E0GA→OrinY、T18D→J6M、M1ED→BMC、自研OrinY→OrinY、E01→`_归档/`）；拿不准的落 `奇瑞/_待归类/`，**绝不猜**。
- 每个平台/项目层建 `project_status.md`（套模板）+ `todo.md` + `AGENTS.md`（用 `assets/AGENTS.child.template.md`，引用继承父级）。
- **把探测到的项目专属约定写进对应层 AGENTS.md 的"本层专属约定"**（T12T 的 Obsidian 同步规则务必落位）。
- 横切资产入 `_专利/`、`_基线/`。

> 数据类平台指标：平台层给锚点（如 `## 功耗预算`），项目层改为 `@REF(../project_status.md#功耗预算)`，不拷贝。

## Phase 4：落地行业 agents 库（--industry）

- 读 `references/industries/<industry>/manifest.md`（默认 adas）。
- 把角色卡与依赖图**落地到企业根 `.pm/agents/<industry>/`**（单份，全树向上引用，不各自拷贝）。
- 按 harness 生成原生 agent 定义：检测到 Claude Code 则在 `.claude/agents/` 生成对应 `<role>.md`；检测到 Hermes 则生成其原生格式。**内容（角色卡）跨 harness 通用，只有 spawn 定义按 harness 落地。** 当前优先 Claude Code + Hermes。
- 若行业包不存在：建空 `.pm/agents/<industry>/`，在报告里提示"该行业库未定义，pm-risk 将降级"。

## Phase 5：git 落定 + 报告

- 企业根 `git init`（若无）→ 确认 `.gitignore` 生效（大二进制不入库）→ `git add -A` → 首提：`chore: pm-init 初始化企业根项目树与SSOT`（中文）。
- 输出**迁移报告**（务必给用户复核）：

```
## pm-init 报告
- 模式：迁移 / 全新
- 企业根：{路径}
- 建树：{列出平台/项目层级}
- 迁移文件：{旧→新映射}
- 保留的项目专属约定：{如 T12T→Obsidian 同步已写入 AGENTS.md}
- _待归类：{需人工分的目录}
- _归档：{如 E01}
- agents 库：{industry} → .pm/agents/ + {harness} 原生定义
- git：首提 {commit hash}
- ⚠️ 待用户确认：{归属存疑项 / 内容存疑项}
```

## 自检（收尾必过）

对照 `references/migration.md` 末尾的"迁移不变量"逐条核：没丢人类内容、专属约定已保留、命名已规整、存疑进 `_待归类`、大二进制未入库、已首提。任一不过，不算完成。

---

## 与其他 pm skill 的关系

- 平台/项目子目录初始化 → `pm-sub-init`（递归）。
- 之后录信息 → `pm-update`/`pm-sub-update`；碎片提炼 → `pm-sum`；风险 → `pm-risk`；一致性 → `pm-sync`；看板 → `pm-status`。
- 全部格式契约共用 `references/formats.md`。
