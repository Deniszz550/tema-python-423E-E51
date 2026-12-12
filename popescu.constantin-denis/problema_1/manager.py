try:
    from employee import Employee
except ImportError:
    from problema_1.employee import Employee

# Parametrii studentului: Popescu Constantin-Denis (tabel: Popescu Costantin-Denis)
# X = 15 (Constantin + Denis = 15 litere; si "Costantin-Denis" = 15 caractere) -> X % 6 == 3
# Y = 7  (Popescu = 7 litere) -> Y // 5 = 1 manager, Y // 6 = 1 task/manager
TEAM_PREFIX = "51_Popescu"


class Manager(Employee):
    """Subclasa a clasei Employee pentru gestionarea managerilor."""
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks = dict(task) if isinstance(task, dict) else {str(task): "New"}
        self.position = position
        if department.startswith(f"{TEAM_PREFIX}_") or department == TEAM_PREFIX:
            self.department = department
        else:
            self.department = f"{TEAM_PREFIX}_{department}"
        Manager.mgr_count += 1

    def display_employee(self):
        """Pentru X % 6 == 3, afiseaza doar cheile de taskuri."""
        print("Chei taskuri:", ", ".join(self.tasks.keys()))

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()


def main():
    X = 15  # Constantin Denis (15 litere) / Costantin-Denis (15 caractere)
    Y = 7   # Popescu (7 litere)
    nr_manageri = Y // 5   # 7 // 5 = 1
    nr_taskuri = Y // 6    # 7 // 6 = 1

    # Creare obiecte Employee
    employees = [
        Employee("Alin", 5000),
        Employee("Mihai", 6200),
    ]

    # Creare Y // 5 obiecte Manager, fiecare cu Y // 6 taskuri
    managers = []
    for i in range(1, nr_manageri + 1):
        taskuri_mgr = {f"Task_{i}_{j}": "In progress" for j in range(1, nr_taskuri + 1)}
        mgr = Manager(
            name=f"Denis Popescu {i}",
            salary=9500,
            task=taskuri_mgr,
            position="Team Lead",
            department="Embedded",
        )
        managers.append(mgr)

    print("=== Obiecte Employee ===")
    for emp in employees:
        emp.display_employee()

    print("\n=== Obiecte Manager (X % 6 == 3 -> doar cheile de taskuri) ===")
    for mgr in managers:
        mgr.display_employee()

    print("\n=== Verificare contoare ===")
    print(f"emp_count (instanta Employee): {employees[0].emp_count}")
    print(f"emp_count (instanta Manager):  {managers[0].emp_count}")
    print(f"mgr_count (instanta Manager):  {managers[0].mgr_count}")
    print(f"Department Manager:            {managers[0].department}")
    employees[0].display_emp_count()


if __name__ == "__main__":
    main()
