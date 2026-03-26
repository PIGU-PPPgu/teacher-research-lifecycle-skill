#!/usr/bin/env python3
"""
多 Agent 调度逻辑（轻量占位实现）

用途：给 Skill 集成时提供统一入口，
根据阶段路由到不同子 Agent。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TaskContext:
    stage: str
    level: str | None = None
    subject: str | None = None
    region: str | None = None
    user_input: str = ""


def run_standards_agent(ctx: TaskContext) -> str:
    return f"[标准检索 Agent] 已接收：level={ctx.level}, region={ctx.region}"


def run_writing_agent(ctx: TaskContext) -> str:
    return f"[内容撰写 Agent] 已接收：subject={ctx.subject}"


def run_review_agent(ctx: TaskContext) -> str:
    return "[质量审核 Agent] 已开始合规检查"


def dispatch(ctx: TaskContext) -> str:
    if ctx.stage == "standards":
        return run_standards_agent(ctx)
    if ctx.stage == "writing":
        return run_writing_agent(ctx)
    if ctx.stage == "review":
        return run_review_agent(ctx)
    return "[Coordinator] 未识别 stage，请使用 standards/writing/review"


def main() -> None:
    demo = TaskContext(stage="standards", level="district", region="示例地区")
    print(dispatch(demo))


if __name__ == "__main__":
    main()
