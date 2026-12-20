class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Monthly Salary: Rs.", round(self.calculate_salary(), 2))



class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus



class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate,
                 hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked



class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend,
                 attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor



def main():

    employees = []

    print("===================================")
    print("     UNIVERSITY PAYROLL SYSTEM")
    print("===================================")

    
    print("\nEnter Full-Time Employee Details")
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    department = input("Department: ")
    base_salary = float(input("Base Salary: Rs. "))
    hra = float(input("HRA: Rs. "))
    da = float(input("DA: Rs. "))
    bonus = float(input("Bonus: Rs. "))

    employees.append(
        FullTimeEmployee(emp_id, name, department,
                         base_salary, hra, da, bonus)
    )

    
    print("\nEnter Part-Time Employee Details")
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    department = input("Department: ")
    hourly_rate = float(input("Hourly Rate: Rs. "))
    hours_worked = float(input("Hours Worked: "))

    employees.append(
        PartTimeEmployee(emp_id, name, department,
                         hourly_rate, hours_worked)
    )

    
    print("\nEnter Intern Details")
    emp_id = input("Employee ID: ")
    name = input("Name: ")
    department = input("Department: ")
    stipend = float(input("Fixed Stipend: Rs. "))
    attendance_factor = float(
        input("Attendance Factor (0 to 1): ")
    )

    employees.append(
        Intern(emp_id, name, department,
               stipend, attendance_factor)
    )

    
    print("\n===================================")
    print("       MONTHLY PAYROLL REPORT")
    print("===================================")

    total_expenditure = 0

    for employee in employees:
        employee.display_info()
        total_expenditure += employee.calculate_salary()

    print("\n-----------------------------------")
    print("Total Employees:", len(employees))
    print("Total Monthly Expenditure: Rs.",
          round(total_expenditure, 2))
    print("-----------------------------------")


if __name__ == "__main__":
    main()
