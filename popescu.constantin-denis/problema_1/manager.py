try:
    from employee import Employee
except ImportError:
    from problema_1.employee import Employee

# X = 15 (Constantin Denis / Costantin-Denis) -> X % 6 = 3
# Y = 7 (Popescu) -> Y//5 = 1 manager, Y//6 = 1 task
PREFIX_ECHIPA = "51_Popescu"


class Manager(Employee):
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks = task if isinstance(task, dict) else {str(task): "New"}
        self.position = position
        if department.startswith(PREFIX_ECHIPA):
            self.department = department
        else:
            self.department = f"{PREFIX_ECHIPA}_{department}"
        Manager.mgr_count += 1

    # pt X % 6 == 3 afisam doar cheile din dict-ul de taskuri
    def display_employee(self):
        print("Task keys:", ", ".join(self.tasks.keys()))

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()


if __name__ == "__main__":
    X = 15
    Y = 7
    nr_mgr = Y // 5
    nr_task = Y // 6

    angajati = [Employee("Alin", 5000), Employee("Mihai", 6200)]

    manageri = []
    for i in range(1, nr_mgr + 1):
        t = {f"Task_{i}_{j}": "In progress" for j in range(1, nr_task + 1)}
        m = Manager(f"Denis Popescu {i}", 9500, t, "Team Lead", "Embedded")
        manageri.append(m)

    print("--- Angajati ---")
    for e in angajati:
        e.display_employee()

    print("\n--- Manageri ---")
    for m in manageri:
        m.display_employee()

    print("\n--- Contoare ---")
    print("emp_count (Employee):", angajati[0].emp_count)
    print("emp_count (Manager):", manageri[0].emp_count)
    print("mgr_count:", manageri[0].mgr_count)
    print("department:", manageri[0].department)