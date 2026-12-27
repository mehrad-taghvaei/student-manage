"""Data models for the student manager. """
from dataclasses import dataclass, asdict
class Student:
    """represent single student"""
    id: int
    name: str
    age: int
    grade: float

    def to_dict(self) -> dict:
        return asdict(self)
    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        return cls(**data)


