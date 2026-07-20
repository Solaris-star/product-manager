#!/usr/bin/env python3
"""pm-sync 确定性一致性 lint。
用法: python3 pm_lint.py <项目根路径>
只诊断不修改；退出码 0=无问题, 1=有问题。
"""
import sys, os, re, glob

def read(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""

def find_todo_ids(todo_text):
    # 形如 T12T-P0-1 或任意 字母数字-P?-数字 / 也收裸 ID
    return set(re.findall(r"[A-Za-z0-9]+-P?\d*-?\d+", todo_text))

def lint(root):
    issues = []
    status_p = os.path.join(root, "project_status.md")
    todo_p = os.path.join(root, "todo.md")
    if not os.path.exists(status_p):
        return [f"❌ 缺少 project_status.md（{root} 可能未初始化）"]
    status = read(status_p)
    todo = read(todo_p)
    todo_ids = find_todo_ids(todo)

    # 1. 命名规整：历史变体
    for variant in ["PROGRESS.md", "PROJECT_STATUS.md", "进度.md", "项目状态.md"]:
        if os.path.exists(os.path.join(root, variant)):
            issues.append(f"⚠️ 命名未规整：发现 {variant}，应统一为 project_status.md")

    # 2. status §7 风险的 关联todo 是否存在
    for m in re.findall(r"关联todo[^\n|]*[:：]?\s*([A-Za-z0-9\-]+)", status):
        if m and m not in todo_ids and m not in ("关联todo", ""):
            issues.append(f"❌ 漂移：status 风险关联的 todo「{m}」在 todo.md 中不存在")

    # 3. 孤儿风险：§7 表格有风险行但无关联 todo 列内容
    sec7 = re.search(r"##\s*7\.?\s*风险(.*?)(\n##\s|\Z)", status, re.S)
    if sec7:
        for line in sec7.group(1).splitlines():
            if line.strip().startswith("|") and "风险" not in line and "----" not in line:
                cells = [c.strip() for c in line.strip("|").split("|")]
                if len(cells) >= 2 and cells[0] and (len(cells) < 5 or not cells[-1]):
                    issues.append(f"⚠️ 孤儿风险（无关联todo，闭环断裂）：{cells[0][:30]}")

    # 4. @REF 失效
    for ref in re.findall(r"@REF\(([^)#]+)#([^)]+)\)", status):
        relpath, anchor = ref
        target = os.path.normpath(os.path.join(root, relpath.strip()))
        if not os.path.exists(target):
            issues.append(f"❌ @REF 失效：目标文件不存在 {relpath.strip()}")
        else:
            ttext = read(target)
            norm = anchor.strip().replace(" ", "")
            heads = [re.sub(r"[#\s]", "", h) for h in re.findall(r"#+\s*(.+)", ttext)]
            if norm not in heads:
                issues.append(f"❌ @REF 失效：{relpath.strip()} 中无锚点「{anchor.strip()}」")

    # 5. 概要锚点：父级 sub:X 对应子目录是否存在
    for x in re.findall(r"<!--\s*sub:([^:]+):start\s*-->", status):
        subdir = os.path.join(root, x.strip())
        # 允许子目录在任意直接子层
        matches = glob.glob(os.path.join(root, "*", x.strip())) + [subdir]
        if not any(os.path.isdir(m) for m in matches):
            issues.append(f"⚠️ 孤儿概要锚点：sub:{x.strip()} 无对应子目录")

    # 6. 子目录有 project_status 却未被父级概要收录
    for child_status in glob.glob(os.path.join(root, "*", "project_status.md")):
        cname = os.path.basename(os.path.dirname(child_status))
        if f"sub:{cname}:start" not in status and re.search(r"##\s*子项目概要", status):
            issues.append(f"⚠️ 漏收：子项目 {cname} 有 project_status 但父级概要未收录")

    # 7. todo 未分级
    if todo:
        graded = re.search(r"##\s*P[012]", todo)
        ungraded = re.findall(r"^\s*-\s*\[[ x]\]", todo, re.M)
        if ungraded and not graded:
            issues.append("⚠️ todo 存在未分级条目（应在 P0/P1/P2 下）")

    return issues

def main():
    if len(sys.argv) < 2:
        print("用法: python3 pm_lint.py <项目根路径>")
        sys.exit(2)
    root = sys.argv[1]
    issues = lint(root)
    print(f"## pm-sync 体检报告：{root}")
    if not issues:
        print("✅ 全部检查通过")
        sys.exit(0)
    for i in issues:
        print(f"- {i}")
    sys.exit(1)

if __name__ == "__main__":
    main()
