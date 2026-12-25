
import json
from pathlib import Path


class ChecklistManager:

    def __init__(self):
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "checklist.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

    def get_tasks(self):
        return self.data["tasks"]

    def get_progress(self):
        tasks = self.get_tasks()

        total_tasks = len(tasks)
        completed_tasks = sum(
            1 for task in tasks if task["completed"]
        )

        pending_tasks = total_tasks - completed_tasks

        percentage = (
            (completed_tasks / total_tasks) * 100
            if total_tasks > 0 else 0
        )

        return {
            "total": total_tasks,
            "completed": completed_tasks,
            "pending": pending_tasks,
            "percentage": percentage
        }

    def complete_task(self, task_id):
        for task in self.data["tasks"]:
            if task["id"] == task_id:
                task["completed"] = True

                self.save_checklist()
                return True

        return False

    def save_checklist(self):
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "checklist.json"
        )

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(self.data, file, indent=4)



if __name__ == "__main__":

    manager = ChecklistManager()

    print("Completing Task 1...")
    manager.complete_task(1)

    print("\nUPDATED ONBOARDING PROGRESS")

    progress = manager.get_progress()

    print("Total Tasks:", progress["total"])
    print("Completed:", progress["completed"])
    print("Pending:", progress["pending"])
    print("Progress:", round(progress["percentage"], 2), "%")

    print("\nUPDATED CHECKLIST")

    for task in manager.get_tasks():
        status = "Completed" if task["completed"] else "Pending"
        print(f'{task["id"]}. {task["task"]} - {status}')
