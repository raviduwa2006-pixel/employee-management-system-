
import csv
import os

FILE_NAME = "employees.csv"


def load_employees():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_employees(employees):
    fields = ["ID", "Name", "Age", "Department", "Job Title"]

    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(employees)


def add_employee():
    employees = load_employees()

    emp_id = input("Enter Employee ID: ").strip()

    if any(emp["ID"] == emp_id for emp in employees):
        print("Employee ID already exists!")
        return

    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    department = input("Enter Department: ").strip()
    job_title = input("Enter Job Title: ").strip()

    if not all([emp_id, name, age, department, job_title]):
        print("All fields are required!")
        return

    if not age.isdigit() or int(age) <= 0:
        print("Please enter a valid age!")
        return

    employee = {
        "ID": emp_id,
        "Name": name,
        "Age": age,
        "Department": department,
        "Job Title": job_title
    }

    employees.append(employee)
    save_employees(employees)

    print("Employee added successfully!")


def view_employees():
    employees = load_employees()

    if not employees:
        print("No employee records found.")
        return

    print("\n--- EMPLOYEE RECORDS ---")

    for emp in employees:
        print("-" * 30)
        for key, value in emp.items():
            print(f"{key}: {value}")


def search_employee():
    employees = load_employees()
    emp_id = input("Enter Employee ID to search: ").strip()

    for emp in employees:
        if emp["ID"] == emp_id:
            print("\nEmployee Found:")
            for key, value in emp.items():
                print(f"{key}: {value}")
            return

    print("Employee not found.")


def update_employee():
    employees = load_employees()
    emp_id = input("Enter Employee ID to update: ").strip()

    for emp in employees:
        if emp["ID"] == emp_id:
            print("Leave a field blank to keep its current value.")

            emp["Name"] = input("New Name: ").strip() or emp["Name"]

            new_age = input("New Age: ").strip()
            if new_age:
                if not new_age.isdigit() or int(new_age) <= 0:
                    print("Invalid age. Update cancelled.")
                    return
                emp["Age"] = new_age

            emp["Department"] = (
                input("New Department: ").strip()
                or emp["Department"]
            )

            emp["Job Title"] = (
                input("New Job Title: ").strip()
                or emp["Job Title"]
            )

            save_employees(employees)
            print("Employee updated successfully!")
            return

    print("Employee not found.")


def delete_employee():
    employees = load_employees()
    emp_id = input("Enter Employee ID to delete: ").strip()

    for emp in employees:
        if emp["ID"] == emp_id:
            employees.remove(emp)
            save_employees(employees)
            print("Employee deleted successfully!")
            return

    print("Employee not found.")


def main():
    while True:
        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_employee()
        elif choice == "5":
            delete_employee()
        elif choice == "6":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
