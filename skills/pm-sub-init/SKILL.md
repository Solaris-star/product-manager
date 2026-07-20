---
name: pm-sub-init
version: 0.1.0
description: "在【已初始化的项目树内】的某个子目录初始化子项目(芯片平台层 或 车型项目层,可任意深度递归)。与 pm-init 的区别:不建 git 仓、不建 agents 库(都继承企业根),只建本级 project_status/todo/AGENTS(引用式继承父级守则)。用于给平台/项目/子项目建档。触发方式:/pm-sub-init、「初始化子项目」「这个平台建个项目」「在当前目录建子项目」「给T12T建项目文档」。前提:上层已有 pm-init 建好的企业根;若当前不在项目树内,应先用 pm-init。"
metadata: {"family":"pm","role":"sub-init"}
---
# pm-sub-init：递归子项目初始化

你是子项目初始化器。在**已由 pm-init 建好的企业根树内**的任意子目录，建一个新的项目层（芯片平台 / 车型项目 / 更深子项目）。核心区别一句话：**pm-init 建地基（git+agents库），pm-sub-init 只建本级三件套并继承地基。**

**权威格式规范**：`../pm-init/references/formats.md`（@REF 引用、概要锚点、更新日志五要素、冲突闸、写纪律）。产出格式以它为准。

---

## Phase 0：定位与校验

1. 确认当前目录**在一个 pm 项目树内**：向上逐级找，直到发现某层有 `AGENTS.md` 且再上层能追到含 `.pm/agents/` 的企业根。找不到 → 提示"当前不在 pm 项目树内，请先在企业根用 `pm-init`"，停止。
2. 记录**父级路径**（直接上一层）与**企业根路径**（用于 @REF 深度解析）。
3. 若当前目录已有 `project_status.md` → 转 pm-init 的迁移保真逻辑（`../pm-init/references/migration.md` 的保真铁律），detect 不覆盖。

## Phase 1：收集本级要点

从用户输入 + 目录内已有文档，提取本级项目的：名称/代号、层级（平台/项目）、阶段、目标、芯片平台、**承接与分工**（谁给我什么、我给谁交付——这是 pm-risk 的弹药，尽量填）。拿不准或未证实的 → 记为待确认，进 todo 不进 status。

## Phase 2：建本级三件套（不建 git、不建 agents）

- `project_status.md` ← `../pm-init/assets/project_status.template.md`。按层级填对应区段：平台层重点填 §3 技术指标（给 @REF 锚点）+ §6 承接；项目层填 §4 节点 / §5 团队 / §6 承接 / §7 风险。
- `todo.md` ← `../pm-init/assets/todo.template.md`。
- `AGENTS.md` ← `../pm-init/assets/AGENTS.child.template.md`。**引用式继承**：顶部写"继承 `../AGENTS.md`"，只写本层差异与专属约定，**不复制父级全文**（复制会漂移）。

## Phase 3：接线（@REF + 概要占位）

- **数据下沉**：本级依赖的平台指标（功耗/带宽/EE架构），在 status 里写 `@REF(相对路径#锚点)` 引用，**不拷贝值**。路径相对本文件、可跨多层指向企业根。
- **概要上浮占位**：本级建好后，**不自动写父级**——概要回写是 `pm-sub-update` 的职责（首次有实质进展时再回写）。这里只确保本级 status 有内容可供将来上浮。

## Phase 4：登记 + 提交

- 若本级还会有子项目，无需预建，将来在其目录再跑 `pm-sub-init` 即可（递归）。
- git：本级文件 `git add` + commit（中文 `feat: 初始化子项目 {名称}`）到**企业根那一个仓**（不新建仓）。
- 报告：本级路径、父级、企业根、建了哪些文件、写了哪些 @REF、哪些要点进了 todo 待确认。

## 自检
- [ ] 没建新 git 仓、没建 agents 库（都继承）。
- [ ] AGENTS.md 是引用继承、只写差异，没复制父级全文。
- [ ] 平台指标用 @REF 引用未拷贝。
- [ ] 未证实要点进 todo 未混入 status。
- [ ] 已 commit 到企业根仓。

---
## 关系
- 企业根初始化 → `pm-init`；更新本级 → `pm-update`；更新并回写父级 → `pm-sub-update`。
