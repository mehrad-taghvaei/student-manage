from pathlib import Path
import pytest
from student_manager.service import StudentService
from student_manager.storage import JsonStorage
@pytest.fixture
def service(tmp_path : Path) -> StudentService:
    return StudentService(JsonStorage(tmp_path / "student.json"))
def test_add_list(service):
    service.add("Ali",20,18.5)
    assert len(service.list_all()) == 1
def delete(service):
    s = service.add("sara",22,19.0)
    assert service.delete(s.id) is True
    assert service.list_all() == []
def test_search(service):
    service.add("mehrad",19,17.5)
    service.add("Sara",25,grade=20)
    result =service.search("sa")
    assert len(result) == 1 and result[0].name == "sara"
def test_update(service):
    s = service.add("abas",21,15.0)
    updated = service.update(s.id,"Reza",21,20)
    assert updated.grade == 20






















