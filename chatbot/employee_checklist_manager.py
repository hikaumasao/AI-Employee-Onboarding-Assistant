
import json
from pathlib import Path


class EmployeeChecklistManager:

    def __init__(self):
        self.file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "employee_checklists.json"
        )

        self.load_data()

    def load_data(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

    def get_tasks(self, employee_id):
        # Always load the latest checklist data
        self.load_data()
        return self.data.get(employee_id, [])

    def get_progress(self, employee_id):
        tasks = self.get_tasks(employee_id)

        total = len(tasks)

        completed = sum(
            1 for task in tasks if task["completed"]
        )

        pending = total - completed

        percentage = (
            (completed / total) * 100
            if total > 0 else 0
        )

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "percentage": round(percentage, 2)
        }

    def complete_task(self, employee_id, task_id):

        tasks = self.get_tasks(employee_id)

        for task in tasks:
            if task["id"] == task_id:
                if task["completed"]:
                    return True

                task["completed"] = True
                self.save_data()
                return True

        return False

    def save_data(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(self.data, file, indent=4)


if __name__ == "__main__":

    manager = EmployeeChecklistManager()

    for employee_id in ["EMP001", "EMP002"]:

        print("\nEmployee:", employee_id)

        progress = manager.get_progress(employee_id)

        print("Total tasks:", progress["total"])
        print("Completed:", progress["completed"])
        print("Pending:", progress["pending"])
        print("Progress:", progress["percentage"], "%")
