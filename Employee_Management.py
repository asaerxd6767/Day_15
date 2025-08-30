class EmployeeManage:
    class Employee:
        def __init__(manage, name, salary: int):
            manage.name = name
            manage.salary = salary

        def get_role(manage):
            return "General Employee"

    class Manager(Employee):
        def get_role(manage):
            return "Manager"


    class Developer(Employee):
        def get_role(manage):
            return "Developer"
