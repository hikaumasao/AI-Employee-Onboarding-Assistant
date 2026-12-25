
import json
from pathlib import Path


class ScheduleManager:

    def __init__(self):
        file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "schedule.json"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)

    def get_schedule(self):
        return self.data["first_week_schedule"]

    def display_schedule(self):
        schedule = self.get_schedule()

        print("\nFIRST WEEK ONBOARDING SCHEDULE")
        print("-" * 40)

        for item in schedule:
            print(f"\n{item['day']}")
            print("Activity:", item["activity"])
            print("Time:", item["time"])


if __name__ == "__main__":

    manager = ScheduleManager()
    manager.display_schedule()
