# Popescu Constantin-Denis — Grupa 423E, Echipa E51 (Popescu, Livciuc)
# X = 16 (Constantin-Denis, cu cratima) -> X % 6 == 4 => Manager afiseaza doar pozitia
# Y = 7  (Popescu)                      -> Y // 5 = 1 manager, Y // 6 = 1 task

X = 16
Y = 7


def make_department(echipa, nume_membri):
    return "_".join([echipa] + nume_membri)


DEPARTAMENT = make_department("E51", ["Popescu", "Livciuc"])  # "E51_Popescu_Livciuc"


class Employee:
    """Clasa de baza pentru toti angajatii."""
    emp_count = 0   # modificat din empCount pentru a corespunde cu restul clasei

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}
        Employee.emp_count += 1

    def display_emp_count(self):
        print(f"Total number of employee(s) is {Employee.emp_count}")

    def display_employee(self):
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__(self):
        Employee.emp_count -= 1

    def update_salary(self, new_salary):
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks.keys():
            if self.tasks[name] == status:
                print(name)


class Manager(Employee):
    """Clasa Manager care mosteneste clasa Employee."""
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        if isinstance(task, dict):
            self.tasks = dict(task)
        elif isinstance(task, list):
            for t in task:
                self.tasks[t] = "New"
        else:
            self.tasks[task] = "New"
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        # X = 16 => X % 6 == 4 => afisam doar pozitia managerului
        print("Position:", self.position)

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()


if __name__ == "__main__":
    # Obiecte din clasa Employee
    emp1 = Employee("Alin", 5000)
    emp2 = Employee("Mihai", 5500)

    # Y // 5 = 1 manager, Y // 6 = 1 task
    mgr1 = Manager(
        name="Popescu Constantin-Denis",
        salary=9500,
        task={"Task_1": "In progress"},
        position="Team Lead",
        department=DEPARTAMENT,
    )

    print("--- Afisare Employee ---")
    emp1.display_employee()
    emp2.display_employee()

    print("\n--- Afisare Manager (X%6 == 4 => doar pozitia) ---")
    mgr1.display_employee()

    print("\n--- Verificare contoare ---")
    print("emp_count (Employee):", emp1.emp_count)
    print("emp_count (Manager): ", mgr1.emp_count)
    print("mgr_count:           ", Manager.mgr_count)
