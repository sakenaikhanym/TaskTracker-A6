import argparse
from tracker import TaskTracker

def main():
    parser = argparse.ArgumentParser(description="Small JSON task tracker")
    parser.add_argument("--file", default="tasks.json")
    sub = parser.add_subparsers(dest="action", required=True)
    add = sub.add_parser("add"); add.add_argument("title")
    sub.add_parser("list")
    for name in ("complete", "delete"):
        p = sub.add_parser(name); p.add_argument("id", type=int)
    args = parser.parse_args()
    tracker = TaskTracker(args.file)
    if args.action == "add":
        print(tracker.add(args.title))
    elif args.action == "list":
        for task in tracker.list_tasks():
            print(task)
    elif args.action == "complete":
        print(tracker.complete(args.id))
    else:
        print(tracker.delete(args.id))

if __name__ == "__main__":
    main()
