---
name: pm-sync
version: 0.1.0
description: "项目文件一致性校验(确定性 lint,不用 subagent、几秒出结果):检查 todo↔status 是否漂移、子项目概要锚点是否过期、风险的关联 todo 是否孤儿、@REF 指针是否指向失效锚点、命名是否规整。用于 update 后顺手体检、或定期防 SSOT 腐化。触发方式:/pm-sync、「校验一致性」「检查项目文件有没有漂移」「体检一下项目文档」「锚点对得上吗」。区别:这是廉价 lint;深度风险分析用 pm-risk。"
metadata: {"family":"pm","role":"sync-lint"}
---
# pm-sync：一致性 lint（防腐廉价体检）

你做**确定性**的一致性检查——不需要 subagent、不烧 token、几秒出结果。SSOT 长期不腐化，靠的就是这种便宜的、频繁的体检，而不是每次都拉起风险评审天团。

**这是 pm-risk 的互补**：pm-risk 贵、深、找隐藏冲突；pm-sync 便宜、浅、找机械漂移。别把两者混用。

---

## 执行：优先用脚本

一致性检查大多是机械对账，用 `scripts/pm_lint.py` 跑（比人眼可靠、可复用）：

```bash
python3 scripts/pm_lint.py <项目根路径>
```

脚本覆盖的检查项：

1. **todo↔status 引用漂移**：status §7 风险里的 `关联todo` ID，在 `todo.md` 里是否存在（反之，todo 里标了关联风险的，status 是否有）。
2. **概要锚点过期**：父级 `<!-- sub:X:start/end -->` 的子项目 X，其目录是否还存在（删了项目却留着概要 = 孤儿锚点）；反之子目录有 project_status 却没被父级概要收录 = 漏收。
3. **孤儿风险**：status §7 有风险但无任何关联 todo（风险没落地成动作 = 闭环断裂）。
4. **@REF 失效**：status 里 `@REF(路径#锚点)` 指向的文件/标题是否真实存在。
5. **命名规整**：是否存在 `PROGRESS.md`/`PROJECT_STATUS.md` 等未规整的历史变体（应统一为小写 `project_status.md`）。
6. **待办分级**：todo 是否有未分级（不在 P0/P1/P2 下）的条目。

## 若脚本不可用（降级）

按上述 6 项逐一人工核对当前项目的 `project_status.md` / `todo.md` / 父级概要。输出同样的问题清单。

## 输出：问题清单（只报告，不自动改）

```
## pm-sync 体检报告：{项目}
- ❌ 漂移：status §7「T12T-P0-9」引用的 todo 不存在
- ⚠️ 孤儿锚点：父级有 sub:E01 概要，但 E01 目录已移除
- ⚠️ 孤儿风险：「6H/6P OS 混淆」无关联 todo（闭环断裂）
- ❌ @REF 失效：@REF(../project_status.md#功耗预算) 目标无此锚点
- ⚠️ 命名：发现 PROGRESS.md 未规整
- ✅ 其余检查通过
建议：{逐条修复动作}。修复用 pm-update / pm-sub-update。
```

**pm-sync 只诊断不自动改**（改 SSOT 是 update 的职责，且需人确认），除非用户明确要它顺带修。

## 自检
- [ ] 6 项都跑了（脚本或人工）。
- [ ] 报告是可执行的问题清单，指明修复入口。
- [ ] 没擅自改 SSOT（除非用户要）。

---
## 关系
- 修复漂移 → `pm-update` / `pm-sub-update`。
- 发现的是深层跨域冲突而非机械漂移 → 转 `pm-risk`。
