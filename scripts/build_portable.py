#!/usr/bin/env python3
"""把理解内核和各模块拼成单文件，给只加载一个 SKILL.md 的产品（WorkBuddy、ChatGPT 知识文件）。

python3 scripts/build_portable.py          # 生成两份副本并重打 WorkBuddy zip
python3 scripts/build_portable.py --check  # 只检查副本是否过期
正本是 skills/ai-thinking/ 下的 SKILL.md 和 modules/；副本不要手改。
"""
import sys, zipfile, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SK = ROOT / "skills" / "ai-thinking"
MODS = ["modules/action.md", "modules/execution.md", "modules/domains/markets.md",
        "modules/domains/video.md", "modules/domains/product.md", "modules/domains/life.md"]
SOUL_OLD = "[`soul.md`](../../soul.md) 始终生效。"
SOUL_NEW = "同目录的 [`soul.md`](soul.md) 始终生效。本文件已把各模块原文接在后面，用到时往下翻。"
LEDGER_OLD = "账本默认放 `~/.agents/memory/ledgers/predictions.csv`，所有项目、所有 AI 工具共用一份，不放进任何会公开发布的目录；"
TARGETS = {
    "portable/workbuddy/ai-thinking/SKILL.md": "账本放在工作区 `ledgers/predictions.csv`，规则放在 `ledgers/rules.csv`；",
    "portable/chatgpt/2-知识文件/ai-thinking-SKILL.md": "账本是用户保管的 `predictions.csv` 和 `rules.csv`，每次对话上传，结束时下载替换；",
}

def combined(ledger):
    core = (SK / "SKILL.md").read_text(encoding="utf-8")
    assert SOUL_OLD in core, "SKILL.md 里找不到 soul.md 那一句"
    out = core.replace(SOUL_OLD, SOUL_NEW).rstrip() + "\n"
    for m in MODS:
        out += f"\n---\n\n<!-- 以下原文来自 {m} -->\n\n" + (SK / m).read_text(encoding="utf-8").rstrip() + "\n"
    assert LEDGER_OLD in out, "execution.md 里找不到账本那一句"
    return out.replace(LEDGER_OLD, ledger)

def main(check):
    bad = []
    for rel, ledger in TARGETS.items():
        p = ROOT / rel; want = combined(ledger)
        if check:
            if not p.exists() or p.read_text(encoding="utf-8") != want: bad.append(rel)
        else:
            p.write_text(want, encoding="utf-8"); print("写入", rel)
    if check:
        print("过期：" + "、".join(bad) if bad else "副本都是最新的"); sys.exit(1 if bad else 0)
    wb = ROOT / "portable/workbuddy"
    import os
    with zipfile.ZipFile(wb / "ai-thinking.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for d, _, fs in sorted(os.walk(wb / "ai-thinking", followlinks=True)):
            for name in sorted(fs):
                f = pathlib.Path(d) / name
                z.write(f.resolve(), f.relative_to(wb))  # 软链接按正本内容打包
    print("重打 portable/workbuddy/ai-thinking.zip")

main("--check" in sys.argv)
