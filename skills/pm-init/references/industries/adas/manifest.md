# ADAS 行业对抗库清单（--industry adas）

> pm-init 把本目录**落地成目标仓的 `.pm/agents/adas/`**，并按 harness 生成原生 agent 定义（Claude Code → `.claude/agents/`，Hermes → 对应位置）。pm-risk 运行时读取落地后的这份库。
>
> **内容 vs 调度解耦**：agent 角色卡是纯 markdown（跨 harness 通用）；怎么 spawn 由本 skill 在落地时按 harness 生成，pm-risk 只按名点将。

## 8 张对抗角色卡（初期 ADAS）

| agent | 专业域 | 主攻假设 |
|-------|--------|---------|
| `tpm` | 技术项目经理 | 节点交付、跨域集成的时间/责任假设 |
| `dre` | 设计发布工程 | 零部件设计发布、变更闭环假设 |
| `thermal` | 热管理 | 散热余量 ⨯ 芯片/算法峰值功耗 |
| `cockpit` | 智能座舱 | 舱驾一体的算力/带宽/域隔离假设 |
| `chassis` | 底盘 | 执行器响应、冗余、线控假设 |
| `arch` | 整车架构/EE | 总线带宽分配、供电、EE架构容量假设 |
| `algo` | 智驾算法（行车/泊车） | 算力需求、传感器配置、E2E/大模型功耗假设 |
| `regu` | 国内外法规 | 各地区法规/认证时间点与功能合规假设 |

> 角色卡正文（每张 agent 的 system prompt / checklist）在构建 pm-risk 时补齐，与 pm-risk skill 同批交付。本清单先定角色边界与主攻方向，供 pm-init 落地骨架。

## 域 × 承接依赖图（骨架）

> pm-risk「先读图后点将」的图。真实边从各项目 `project_status.md §6 承接与分工` 现场抽取；这里给通用先验骨架。

```
algo ──需要算力/功耗──▶ arch ──分配带宽/供电──▶ cockpit(舱驾一体)
 │                         │
 └──峰值功耗──▶ thermal ◀──散热余量──┘
chassis ──线控响应──▶ algo(泊车)
regu ──合规时点──▶ tpm ──节点──▶ (全域)
dre ──设计发布──▶ (硬件相关域)
```

**攻击范式**：沿边让下游质问上游的兜底假设——"你凭什么假设我能给你这个余量/带宽/时点？"judge 汇总真正的**交界冲突**（反群思：不因多数 agent 沉默就判无风险）。

## 按项目点将（不是全上）

主会话 agent 依据项目 `project_status.md §1 概览 + §6 承接`，只拉相关域：
- 舱驾一体域控（如 T12T）→ `cockpit arch algo thermal tpm`（`chassis` 通常不上）。
- 纯行泊智驾 → `algo arch thermal regu tpm`。
- 全上会让半数 agent 硬凑存在感，浪费 token 且稀释 judge 信号。
