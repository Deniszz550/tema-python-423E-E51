import gc
import pytest

try:
    from employee import Employee
    from manager import Manager
except ImportError:
    from problema_1.employee import Employee
    from problema_1.manager import Manager


@pytest.fixture(autouse=True)
def reset_counters():
    """Reseteaza contoarele de clasa inainte si dupa fiecare test."""
    gc.collect()
    Employee.emp_count = 0
    Manager.mgr_count = 0
    yield
    gc.collect()
    Employee.emp_count = 0
    Manager.mgr_count = 0


def test_employee_creation_and_emp_count():
    emp = Employee("Alin", 5000)
    assert emp.name == "Alin"
    assert emp.salary == 5000
    assert emp.tasks == {}
    assert emp.emp_count == 1
    assert Employee.emp_count == 1


def test_employee_display_emp_count_bugfix(capsys):
    emp = Employee("Alin", 5000)
    emp.display_emp_count()
    captured = capsys.readouterr().out
    assert "Total number of employee(s) is 1" in captured


def test_employee_update_salary_and_modify_task():
    emp = Employee("Mihai", 6000)
    emp.update_salary(6800)
    emp.modify_task("Code Review", "Completed")
    assert emp.salary == 6800
    assert emp.tasks["Code Review"] == "Completed"


def test_manager_inheritance_and_counters():
    emp = Employee("Alin", 5000)
    mgr = Manager("Denis", 9500, {"Task_1_1": "In progress"}, "Team Lead", "Embedded")
    assert isinstance(mgr, Employee)
    assert isinstance(mgr, Manager)
    assert Manager.mgr_count == 1
    assert Employee.emp_count == 2
    assert emp.emp_count == mgr.emp_count == 2


def test_manager_department_prefix_and_position():
    mgr = Manager("Denis", 9500, {"Audit": "New"}, "Team Lead", "Embedded")
    assert mgr.position == "Team Lead"
    assert mgr.department == "51_Popescu_Embedded"
    assert len(mgr.tasks) == 1


def test_manager_display_employee_only_task_keys(capsys):
    mgr = Manager(
        "Denis",
        9500,
        {"Task_1_1": "In progress"},
        "Team Lead",
        "Embedded",
    )
    mgr.display_employee()
    out = capsys.readouterr().out.strip()
    assert "Task_1_1" in out
    assert "In progress" not in out
    assert "9500" not in out
    assert "Denis" not in out
    assert "Team Lead" not in out


def test_manager_destructor_decrements_both_counters():
    mgr = Manager("Denis", 9500, {"Task_1_1": "New"}, "QA", "Testing")
    assert Employee.emp_count == 1
    assert Manager.mgr_count == 1
    del mgr
    gc.collect()
    assert Manager.mgr_count == 0
    assert Employee.emp_count == 0
