empfile = "employees.txt"

class EmployeeManagement:

    # Add Employee
    def add_employee(self):

        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        salary = input("Enter Salary: ")

        with open(empfile, "a") as file:
            file.write(f"{emp_id},{name},{department},{salary}\n")

        print("Employee Added Successfully")


    # View Employee
    def view_employee(self):

        try:
            employees = []

            with open(empfile, "r") as file:

                for line in file:

                    line = line.strip()

                    if not line:
                        continue

                    data = line.split(",")

                    if len(data) != 4:
                        print("Skipping Invalid Record:", line)
                        continue

                    emp_id, name, department, salary = data #unpacking data

                    employee = {
                        "ID": emp_id,
                        "Name": name,
                        "Department": department,
                        "Salary": salary
                    }

                    employees.append(employee)

            if len(employees) == 0:
                print("No Employee Records Found")
            else:
                print("\nEmployee Details\n")

                for employee in employees:
                    print(employee)

        except FileNotFoundError:
            print("No Employee Records Found")

    # Search Employee
    def search_employee(self):

        try:
            emp_id = input("Enter Employee ID to Search: ")

            found = False

            with open(empfile, "r") as file:

                for line in file:

                    line = line.strip()

                    if not line:
                        continue

                    data = line.split(",")

                    if len(data) != 4:
                        continue

                    id, name, department, salary = data

                    if id == emp_id:
                        print("\nEmployee Found")
                        print({
                            "ID": id,
                            "Name": name,
                            "Department": department,
                            "Salary": salary
                        })
                        found = True
                        break

            if not found:
                print("Employee Not Found")

        except FileNotFoundError:
            print("No Employee Records Found")

    # Update Employee
    def update_employee(self):

        try:
            employees = []

            with open(empfile, "r") as file:

                for line in file:

                    line = line.strip()

                    if not line:
                        continue

                    data = line.split(",")

                    if len(data) != 4:
                        continue

                    id, name, department, salary = data

                    employees.append({
                        "ID": id,
                        "Name": name,
                        "Department": department,
                        "Salary": salary
                    })

            emp_id = input("Enter Employee ID to Update: ")

            found = False

            for employee in employees:

                if employee["ID"] == emp_id:

                    employee["Name"] = input("Enter New Name: ")
                    employee["Department"] = input("Enter New Department: ")
                    employee["Salary"] = input("Enter New Salary: ")

                    found = True
                    break

            if found:

                with open(empfile, "w") as file:

                    for employee in employees:
                        file.write(
                            f"{employee['ID']},{employee['Name']},{employee['Department']},{employee['Salary']}\n"
                        )

                print("Employee Updated Successfully")

            else:
                print("Employee Not Found")

        except FileNotFoundError:
            print("No Employee Records Found")

    # Delete Employee
    def delete_employee(self):

        try:
            employees = []

            with open(empfile, "r") as file:

                for line in file:

                    line = line.strip()

                    if not line:
                        continue

                    data = line.split(",")

                    if len(data) != 4:
                        continue

                    id, name, department, salary = data

                    employees.append({
                        "ID": id,
                        "Name": name,
                        "Department": department,
                        "Salary": salary
                    })

            emp_id = input("Enter Employee ID to Delete: ")

            found = False

            with open(empfile, "w") as file:



                for employee in employees:

                    if employee["ID"] != emp_id:

                        file.write(
                            f"{employee['ID']},{employee['Name']},{employee['Department']},{employee['Salary']}\n"
                        )

                    else:
                        found = True

            if found:
                print("Employee Deleted Successfully")
            else:
                print("Employee Not Found")

        except FileNotFoundError:
            print("No Employee Records Found")

    # Show File Content
    def show_file(self):

        try:

            with open(empfile, "r") as file:

                print("\nStored Data in File\n")
                print(file.read())

        except FileNotFoundError:
            print("File Not Found")


obj = EmployeeManagement()

while True:

    print("\n========== EMPLOYEE MANAGEMENT SYSTEM ==========")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Show File Content")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        obj.add_employee()

    elif choice == "2":
        obj.view_employee()

    elif choice == "3":
        obj.search_employee()

    elif choice == "4":
        obj.update_employee()

    elif choice == "5":
        obj.delete_employee()

    elif choice == "6":
        obj.show_file()

    elif choice == "7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")