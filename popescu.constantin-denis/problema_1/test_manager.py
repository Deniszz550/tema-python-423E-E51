from employee import Employee, Manager, DEPARTAMENT, make_department


def reset_contoare():
    Employee.emp_count = 0
    Manager.mgr_count = 0


def test_creare_employee():
    reset_contoare()
    angajat = Employee("Alin", 5000)
    assert angajat.name == "Alin"
    assert angajat.salary == 5000
    assert Employee.emp_count == 1

    angajat.update_salary(6200)
    assert angajat.salary == 6200


def test_taskuri_employee():
    reset_contoare()
    angajat = Employee("Mihai", 5500)
    angajat.modify_task("Raport")
    angajat.modify_task("Testare", "Completed")
    assert angajat.tasks == {"Raport": "New", "Testare": "Completed"}


def test_mostenire_manager():
    reset_contoare()
    angajat = Employee("Alin", 5000)
    mgr = Manager("Popescu Constantin-Denis", 9500, {"Task_1": "In progress"}, "Team Lead", DEPARTAMENT)

    assert isinstance(mgr, Employee)
    assert Employee.emp_count == 2
    assert Manager.mgr_count == 1
    assert angajat.emp_count == mgr.emp_count == 2


def test_departament_echipa():
    reset_contoare()
    dep = make_department("E51", ["Popescu", "Livciuc"])
    assert dep == "E51_Popescu_Livciuc"

    mgr = Manager("Popescu Constantin-Denis", 9500, "Task_1", "Team Lead", dep)
    assert mgr.department == "E51_Popescu_Livciuc"
    assert mgr.position == "Team Lead"


def test_taskuri_manager():
    reset_contoare()
    m1 = Manager("Denis", 8000, "Analiza", "Dev", DEPARTAMENT)
    m2 = Manager("Livciuc", 8200, ["Cod", "Teste"], "QA", DEPARTAMENT)
    assert m1.tasks == {"Analiza": "New"}
    assert m2.tasks == {"Cod": "New", "Teste": "New"}


def test_afisare_doar_pozitie(capsys):
    reset_contoare()
    mgr = Manager("Popescu Constantin-Denis", 9500, {"Task_1": "New"}, "Team Lead", DEPARTAMENT)
    mgr.display_employee()

    afisat = capsys.readouterr().out
    assert "Position: Team Lead" in afisat
    assert "Popescu" not in afisat
    assert "9500" not in afisat


def test_stergere_obiecte():
    reset_contoare()
    mgr = Manager("Popescu Constantin-Denis", 9500, {"Task_1": "New"}, "Team Lead", DEPARTAMENT)
    assert Employee.emp_count == 1
    assert Manager.mgr_count == 1

    del mgr
    assert Employee.emp_count == 0
    assert Manager.mgr_count == 0
