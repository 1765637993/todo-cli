"""
CLI 层 —— 只负责解析用户命令和展示结果，不包含业务逻辑。

用法：
  python todo.py add "买牛奶"
  python todo.py list
  python todo.py done <id>
  python todo.py del <id>
"""

import argparse
import sys

from service import add_task, list_tasks, finish_task, delete_task


def cmd_add(args):
    task = add_task(args.title)
    print(f"✅ 已添加 [{task['id']}] {task['title']}")


def cmd_list(args):
    tasks = list_tasks(status=args.status)
    if not tasks:
        status_hint = {"all": "还没有", "active": "没有未完成的", "done": "没有已完成的"}
        print(f"📭 {status_hint.get(args.status, '没有')}任务")
        return

    # 统计
    total = len(tasks)
    done_count = sum(1 for t in tasks if t["done"])
    print(f"📋 共 {total} 项，已完成 {done_count} 项\n")

    for t in tasks:
        icon = "✅" if t["done"] else "⬜"
        print(f"  {icon}  [{t['id']}]  {t['title']}")


def cmd_done(args):
    task = finish_task(args.id)
    if task is None:
        print(f"❌ 找不到任务 '{args.id}'")
        sys.exit(1)
    print(f"🎉 已完成 [{task['id']}] {task['title']}")


def cmd_del(args):
    ok = delete_task(args.id)
    if not ok:
        print(f"❌ 找不到任务 '{args.id}'")
        sys.exit(1)
    print(f"🗑️  已删除 [{args.id}]")


def main():
    parser = argparse.ArgumentParser(description="📝 Todo CLI — 简单的命令行待办事项")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    p_add = subparsers.add_parser("add", help="添加任务")
    p_add.add_argument("title", help="任务描述")
    p_add.set_defaults(func=cmd_add)

    # list
    p_list = subparsers.add_parser("list", help="列出任务")
    p_list.add_argument("--status", "-s", default="all",
                        choices=["all", "active", "done"], help="筛选状态")
    p_list.set_defaults(func=cmd_list)

    # done
    p_done = subparsers.add_parser("done", help="标记完成")
    p_done.add_argument("id", help="任务 ID")
    p_done.set_defaults(func=cmd_done)

    # del
    p_del = subparsers.add_parser("del", help="删除任务")
    p_del.add_argument("id", help="任务 ID")
    p_del.set_defaults(func=cmd_del)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
