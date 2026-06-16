"""
业务层 —— 负责任务的增删改查逻辑，不关心数据存在哪。

CLI 层调用这里，这里调用存储层。
"""

import uuid
from datetime import datetime, timezone

from typing import Optional

from storage import load, save


def add_task(title: str) -> dict:
    """添加新任务，返回创建的任务"""
    tasks = load()
    task = {
        "id": uuid.uuid4().hex[:8],  # 短 ID，方便输入
        "title": title.strip(),
        "done": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    tasks.append(task)
    save(tasks)
    return task


def list_tasks(status: str = "all") -> list[dict]:
    """
    列出任务。
    status: "all" | "active" | "done"
    """
    tasks = load()
    if status == "active":
        return [t for t in tasks if not t["done"]]
    if status == "done":
        return [t for t in tasks if t["done"]]
    return tasks


def finish_task(task_id: str) -> Optional[dict]:
    """标记任务为完成，返回更新后的任务（找不到返回 None）"""
    tasks = load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save(tasks)
            return t
    return None


def delete_task(task_id: str) -> bool:
    """删除任务，返回是否成功"""
    tasks = load()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        return False  # 没找到
    save(new_tasks)
    return True
