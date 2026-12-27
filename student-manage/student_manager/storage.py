import json
from pathlib import Path
from typing import List
from .model import Student
class JsonStorage:
    """json storage for students"""
    def __init__(self,path : Path) -> None:
        self.path = Path
        if not path.exists():
            path.write_text("[]",encoding="utf-8")
    def load(self) -> List[Student]:
        raw = json.load(self.path.read_text(encoding="utf-8"))
        return [Student.from_dict(item) for item in raw]
    def save(self,students : List[Student]) -> None:
        data = [s.to_dict() for s in students]
        self.path.write_text(json.dumps(data,ensure_ascii=False,indent=4),encoding="utf-8")
