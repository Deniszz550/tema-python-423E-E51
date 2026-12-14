import pytest

from employee import Employee, Manager, make_department


def reset_contoare():
    Employee.emp_count = 0
    Manager.mgr_count = 0


def test_manager_e_employee():
    reset_contoare()
    m = Manager("Denis", 9500, {"t1": "New", "t2": "Blocked"}, "Team Lead", "E51_Popescu_Livciuc")
    assert isinstance(m, Employee)


def test_atribute_constructor():
    reset_contoare()
    m = Manager("Denis", 9500, {"t1": "New", "t2": "Blocked"}, "Team Lead", "E51_Popescu_Livciuc")
    assert m.name == "Denis"
    assert m.salary == 9500
    assert m.position == "Team Lead"
    assert m.department == "E51_Popescu_Livciuc"
    assert m.tasks == {"t1": "New", "t2": "Blocked"}


def test_task_ca_string_sau_lista():
    reset_contoare()
    m1 = Manager("A", 1, "raport", "Dev", "E51_Popescu_Livciuc")
    m2 = Manager("B", 1, ["a", "b"], "QA", "E51_Popescu_Livciuc")
    assert m1.tasks == {"raport": "New"}
    assert m2.tasks == {"a": "New", "b": "New"}


def test_contoare_cresc_si_scad():
    reset_contoare()
    emp_inainte, mgr_inainte = Employee.emp_count, Manager.mgr_count
    m = Manager("C", 1, "x", "Dev", "E51_Popescu_Livciuc")
    assert Manager.mgr_count == mgr_inainte + 1
    assert Employee.emp_count == emp_inainte + 1
    del m
    assert Manager.mgr_count == mgr_inainte
    assert Employee.emp_count == emp_inainte


def test_employee_simplu_nu_creste_mgr_count():
    reset_contoare()
    mgr_inainte = Manager.mgr_count
    e = Employee("D", 1)
    assert Manager.mgr_count == mgr_inainte
    del e


def test_display_employee_afiseaza_doar_pozitia(capsys):
    reset_contoare()
    m = Manager("Denis", 9500, {"t1": "New", "t2": "Blocked"}, "Team Lead", "E51_Popescu_Livciuc")
    m.display_employee()
    out = capsys.readouterr().out
    assert "Team Lead" in out
    assert "Denis" not in out
    assert "9500" not in out


def test_make_department():
    assert make_department("E51", ["Popescu", "Livciuc"]) == "E51_Popescu_Livciuc"