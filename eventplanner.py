class Task:
    def __init__(self, name, priority, due_date):
        self.name = name
        self.priority = priority  # Lower number means higher priority
        self.due_date = due_date

    def __repr__(self):
        return f"{self.name} (Priority: {self.priority}, Due: {self.due_date})"

class EventPlanner:
    def __init__(self):
        self.tasks = []

    def add_task(self):
        name = input("Enter task name: ")
        priority = int(input("Enter priority (lower number = higher priority): "))
        due_date = input("Enter due date (YYYY-MM-DD): ")
        self.tasks.append(Task(name, priority, due_date))

    def sort_by_priority(self):
        return sorted(self.tasks, key=lambda task: task.priority)

    def filter_by_due_date(self):
        due_date = input("Enter due date to filter (YYYY-MM-DD): ")
        filtered_tasks = [task for task in self.tasks if task.due_date == due_date]
        if filtered_tasks:
            print("\nTasks due on", due_date)
            for task in filtered_tasks:
                print(task)
        else:
            print("\nNo tasks found for the given due date.")

    def display_tasks(self):
        if self.tasks:
            print("\nCurrent Tasks:")
            for task in self.tasks:
                print(task)
        else:
            print("\nNo tasks available.")

def main():
    planner = EventPlanner()
    print("\nEvent Planner - Task Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Sort Tasks by Priority")
    print("4. Filter Tasks by Due Date")
    print("5. Exit")
    while True:
        

        choice = input("Choose an option: ")

        if choice == '1':
            planner.add_task()
        elif choice == '2':
            planner.display_tasks()
        elif choice == '3':
            sorted_tasks = planner.sort_by_priority()
            print("\nTasks sorted by priority:")
            for task in sorted_tasks:
                print(task)
        elif choice == '4':
            planner.filter_by_due_date()
        elif choice == '5':
            print("Exiting event planner. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()
