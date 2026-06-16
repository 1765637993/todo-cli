"""测试存储层"""
from pathlib import Path
from unittest.mock import patch

from storage import load, save

SAMPLE = [
    {"id": "abc123", "title": "测试任务", "done": False},
    {"id": "def456", "title": "已完成任务", "done": True},
]


def test_save_and_load(tmp_path):
    """保存后再读取，数据应该一致"""
    fake_file = tmp_path / "test.json"
    with patch("storage.DATA_FILE", fake_file):
        save(SAMPLE)
        assert fake_file.exists()
        result = load()
        assert result == SAMPLE


def test_load_no_file(tmp_path):
    """文件不存在时返回空列表"""
    fake_file = tmp_path / "nonexistent.json"
    with patch("storage.DATA_FILE", fake_file):
        assert load() == []


def test_load_bad_json(tmp_path):
    """损坏的 JSON 文件返回空列表（不崩溃）"""
    fake_file = tmp_path / "bad.json"
    fake_file.write_text("这不是 JSON", encoding="utf-8")
    with patch("storage.DATA_FILE", fake_file):
        assert load() == []
