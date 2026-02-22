class Employee:
    def __init__(self, name, employee_id, department, hire_date):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        self.hire_date = hire_date

    def clock_in(self):
        print(self.name, "ishga kirdi")

    def clock_out(self):
        print(self.name, "ishdan chiqdi")

    def get_responsibilities(self):
        print("Vazifalari bajarilmoqda")

    def request_leave(self):
        print(self.name, "ta'til so‘radi")

    def get_info(self):
        print(self.name, self.employee_id, self.department, self.hire_date)


class Manager(Employee):
    def __init__(self, name, employee_id, department, hire_date, team_size, meeting_schedule):
        super().__init__(name, employee_id, department, hire_date)
        self.team_size = team_size
        self.meeting_schedule = meeting_schedule


class Developer(Employee):
    def __init__(self, name, employee_id, department, hire_date, programming_languages, current_project):
        super().__init__(name, employee_id, department, hire_date)
        self.programming_languages = programming_languages
        self.current_project = current_project


class Designer(Employee):
    def __init__(self, name, employee_id, department, hire_date, design_tools, portfolio_url):
        super().__init__(name, employee_id, department, hire_date)
        self.design_tools = design_tools
        self.portfolio_url = portfolio_url


class SalesRep(Employee):
    def __init__(self, name, employee_id, department, hire_date, territory, clients_list):
        super().__init__(name, employee_id, department, hire_date)
        self.territory = territory
        self.clients_list = clients_list


# Obyektlar
m1 = Manager("Ali", "M01", "Boshqaruv", "2022-01-10", 5, ["Dushanba", "Payshanba"])
d1 = Developer("Vali", "D01", "IT", "2023-03-12", ["Python", "JS"], "Web App")
ds1 = Designer("Hasan", "DS01", "Dizayn", "2021-07-05", ["Figma", "PS"], "site.com")
s1 = SalesRep("Olim", "S01", "Savdo", "2024-02-01", "Toshkent", ["Client1", "Client2"])

staff = [m1, d1, ds1, s1]

for e in staff:
    e.clock_in()
    e.get_responsibilities()
    e.request_leave()
    e.clock_out()
    e.get_info()
    print("-" * 30)
