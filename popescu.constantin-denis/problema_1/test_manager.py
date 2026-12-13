import gc
import pytest

try:
    from employee import Employee
    from manager import Manager
except ImportError:
    from problema_1.employee import Employee
    from problema_1.manager import Manager


@pytest.fixture(autouse=True)
def curata_contoare():
    gc.collect()
    Employee.emp_count = 0
    Manager.mgr_count = 0
    yield
    gc.collect()
    Employee.emp_count = 0
    Manager.mgr_count = 0


def test_employee_init():
    e = Employee("Alin", 5000)
    assert e.name == "Alin"
    assert e.salary == 5000
    assert e.emp_count == 1


def test_display_emp_count(capsys):
    e = Employee("Alin", 5000)
    e.display_emp_count()
    out = capsys.readouterr().out
    assert "1" in out


def test_update_salary_si_task():
    e = Employee("Mihai", 6000)
    e.update_salary(6800)
    e.modify_task("Verificare", "Completed")
    assert e.salary == 6800
    assert e.tasks["Verificare"] == "Completed"


def test_manager_mostenire():
    e = Employee("Alin", 5000)
    m = Manager("Denis", 9500, {"Task_1_1": "In progress"}, "Team Lead", "Embedded")
    assert isinstance(m, Employee)
    assert Manager.mgr_count == 1
    assert e.emp_count == m.emp_count == 2


def test_manager_department():
    m = Manager("Denis", 9500, {"Audit": "New"}, "Team Lead", "Embedded")
    assert m.department == "51_Popescu_Embedded"
    assert m.position == "Team Lead"


def test_manager_display_doar_pozitie(capsys):
    m = Manager("Denis", 9500, {"Task_1_1": "In progress"}, "Team Lead", "Embedded")
    m.display_employee()
    out = capsys.readouterr().out
    assert "Team Lead" in out
    assert "Task_1_1" not in out
    assert "9500" not in out
    assert "Embedded" not in out


def test_destructor():
    m = Manager("Denis", 9500, {"Task_1_1": "New"}, "QA", "Testing")
    assert Employee.emp_count == 1
    assert Manager.mgr_count == 1
    del m
    gc.collect()
    assert Employee.emp_count == 0
    assert Manager.mgr_count == 0
