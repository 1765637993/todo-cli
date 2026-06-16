"""测试业务层"""
from unittest.mock import patch

from service import add_task, list_tasks, finish_task, delete_task


def test_add_task():
    """添加任务后应出现在列表中"""
    with patch("service.load", return_value=[]), \
         patch("service.save") as mock_save:
        task = add_task("测试")
        assert task["title"] == "测试"
        assert task["done"] is False
        assert "id" in task
        mock_save.assert_called_once()


def test_list_all():
    with patch("service.load", return_value=[
        {"id": "1", "title": "A", "done": False},
        {"id": "2", "title": "B", "done": True},
    ]):
        assert len(list_tasks("all")) == 2
        assert len(list_tasks("active")) == 1
        assert len(list_tasks("done")) == 1


def test_finish_task_found():
    tasks = [{"id": "x", "title": "T", "done": False}]
    with patch("service.load", return_value=tasks), \
         patch("service.save") as mock_save:
        result = finish_task("x")
        assert result is not None
        assert result["done"] is True
        mock_save.assert_called_once()


def test_finish_task_not_found():
    with patch("service.load", return_value=[]):
        assert finish_task("not-exist") is None


def test_delete_task_found():
    tasks = [{"id": "y", "title": "T", "done": False}]
    with patch("service.load", return_value=tasks), \
         patch("service.save") as mock_save:
        assert delete_task("y") is True
        mock_save.assert_called_once()


def test_delete_task_not_found():
    with patch("service.load", return_value=[]):
        assert delete_task("z") is False
