
import json
from pathlib import Path


class EmployeeManager:

    def __init__(self):
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "employees.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

    def get_all_employees(self):
        return self.data["employees"]

    def get_employee(self, employee_id):
        for employee in self.data["employees"]:
            if employee["employee_id"] == employee_id:
                return employee

        return None

    def display_employee(self, employee_id):
        employee = self.get_employee(employee_id)

        if employee:
            print("\nEMPLOYEE PROFILE")
            print("-" * 35)

            print("Employee ID:", employee["employee_id"])
            print("Name:", employee["name"])
            print("Department:", employee["department"])
            print("Role:", employee["role"])
            print("Joining Date:", employee["joining_date"])
            print("Email:", employee["email"])

        else:
            print("Employee not found.")


if __name__ == "__main__":

    manager = EmployeeManager()

    manager.display_employee("EMP001")
