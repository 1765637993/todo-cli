"""
存储层 —— 只负责读写 JSON 文件，不关心业务逻辑。

换存储（比如改 SQLite）只需改这个文件。
"""

import json
import os
from pathlib import Path
from typing import Optional

# 数据文件放在用户主目录，不污染项目目录
DATA_FILE = Path.home() / ".todo-cli.json"


def load() -> list[dict]:
    """从文件读取所有任务，文件不存在则返回空列表"""
    if not DATA_FILE.exists():
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save(tasks: list[dict]) -> None:
    """把所有任务写入文件"""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
