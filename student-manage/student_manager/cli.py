import argparse
from pathlib import Path
from .service import StudentService
from .storage import JsonStorage
def build_parser() -> argparse.ArgumentParser:
    argparse_1 = argparse.ArgumentParser(description="Student Manager CLI")
    sub =argparse_1.add_subparsers(dest="command",required=True)
    p_add = sub.add_parser("add",help ="Add a student")
    p_add.add_argument("name")
    p_add.add_argument("age",type = int)
    p_add.add_argument("grade",type = int)
    sub.add_parser("list",help = "list all students")
    p_del = sub.add_parser("delete",help = "delete students by id")
    p_del.add_argument("id",type = int)
    p_search = sub.add_parser("search",help = "search students by name")
    p_search.add_argument("keyword",type = str)
    p_update = sub.add_parser("update",help = "update students")
    p_update.add_argument("id",type = int)
    p_update.add_argument("name",nargs="?",type=int)
    p_update.add_argument("age", nargs="?",type=int)
    p_update.add_argument("grade", nargs="?",type=float)
    return argparse_1
def _print_student(s):
    print(f"{s.id} {s.name} | age : {s.age} | grade : {s.grade}")
def main():
    args = build_parser().parse_args()
    service = StudentService(JsonStorage(Path("students.json")))
    if args.command == "add":
        s = service.add(args.name,args.age,args.grade)
        print(f"adede {s}")
    elif args.command == "list":
        students = service.list_all()
        if not students:
            print("no students")
        for s in students:
            _print_student(s)
    elif args.command == "delete":
        print("deleted" if service.delete(args.id) else  "not found")
    elif args.command == "search":
        for s in service.search(args.keyword):
            _print_student(s)
    elif args.command == "update":
        s = service.update(args.id,args.name,args.age,args.grade)
        print(f"Updated :  {s} " if s else "not found")












































