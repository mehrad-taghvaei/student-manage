"""Business logic for managing students"""
from typing import List,Optional
from .model import Student
from .storage import JsonStorage
class StudentService:
    """CRUD"""
    def __init__(self,storage : JsonStorage) -> None:
        self.storage = storage
        self._students = List[Student] = storage.load()
    def add(self,name : str,age : int,grade : float) -> Student:
        new_id =  max((s.id for s in self._student),default = 0) + 1
        student = Student(id =new_id,name=name,age=age,grade=grade)
        self._students.append(student)
        self._save()
    def list_all(self):
        return list(self._students)
    def find_by_id(self,student_id : int) -> Optional[Student]:
        return next((s for s in self._students if s.id == student_id))
    def update(self,student_id : int,name : Optional[str] = None,age : Optional[int] = None,grade :Optional[float] = None) -> Optional[Student]:
        student = self.find_by_id(student_id)
        if student is None:
            return None
        if name is not None:
            student.name = name
        if age is not  None:
            student.age = age
        if grade is not None:
            student.grade = grade
        self._save()
        return student
    def delete(self,student_id : int) -> bool:
        for i,s in enumerate(self._students):
            if s.id == student_id:
                del self._students[i]
                self._save()
                return True
            return False
    def search(self,keywortd : str) -> List[Student]:
        kw = keywortd.lower()
        return [s for s in self._students if kw in s.name.lower()]
    def _save(self) -> None:
        self.storage.save(self._students)





