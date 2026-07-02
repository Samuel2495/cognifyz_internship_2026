import os
import sys
from datetime import datetime

# ==========================================
# Step 1: Define the Task Model Class
# ==========================================
class Task:
    def __init__(self, task_id: int, title: str, category: str = "General"):
        self.id = task_id
        self.title = title
        self.category = category.upper()
        self.status = "PENDING"  # PENDING, IN_PROGRESS, COMPLETED
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    def update_details(self, title: str = None, status: str = None, category: str = None):
        """Handles structural updates to the Task instance attributes."""
        if title:
            self.title = title
        if category:
            self.category = category.upper()
        if status:
            clean_status = status.upper().replace(" ", "_")
            if clean_status in ["PENDING", "IN_PROGRESS", "COMPLETED"]:
                self.status = clean_status


# ==========================================
# CRUD System Controller Engine
# ==========================================
class TaskEngine:
    def __init__(self):
        self.tasks = []
        self.counter = 1
        self._seed_initial_data()

    def _seed_initial_data(self):
        """Pre-populate with initial test cases for easy demonstration."""
        self.create_task("Optimize SQL DB Indexing profiles", "Backend")
        self.create_task("Review internship codebase requirements", "Docs")
        self.tasks[0].status = "IN_PROGRESS"

    # --- CREATE ---
    def create_task(self, title: str, category: str = "General") -> int:
        new_task = Task(self.counter, title, category)
        self.tasks.append(new_task)
        self.counter += 1
        return new_task.id

    # --- READ ---
    def display_board(self, status_filter: str = None):
        """Renders tasks inside a structured ASCII data table matrix."""
        # Color codes for a premium terminal appearance
        CYAN, GREEN, YELLOW, RESET = "\033[96m", "\033[92m", "\033[93m", "\033[0m"
        STATUS_COLORS = {"PENDING": YELLOW, "IN_PROGRESS": CYAN, "COMPLETED": GREEN}

        filtered_tasks = self.tasks
        if status_filter:
            filtered_tasks = [t for t in self.tasks if t.status == status_filter.upper()]

        if not filtered_tasks:
            print("\n ℹ️ No tasks found matching current view parameters.")
            return

        print(f"\n{'─'*85}")
        print(f"{'ID':<5} │ {'TASK TITLE':<35} │ {'CATEGORY':<12} │ {'STATUS':<15} │ {'CREATED'}")
        print(f"{'─'*85}")

        for t in filtered_tasks:
            col = STATUS_COLORS.get(t.status, RESET)
            status_str = f"{col}● {t.status:<12}{RESET}"
            title_truncated = t.title[:33] + "..." if len(t.title) > 35 else t.title
            print(f"{t.id:<5} │ {title_truncated:<35} │ {t.category:<12} │ {status_str} │ {t.created_at}")
        print(f"{'─'*85}\n")

    # --- UPDATE ---
    def update_task(self, task_id: int, **kwargs) -> bool:
        for t in self.tasks:
            if t.id == task_id:
                t.update_details(**kwargs)
                return True
        return False

    # --- DELETE ---
    def delete_task(self, task_id: int) -> bool:
        for i, t in enumerate(self.tasks):
            if t.id == task_id:
                del self.tasks[i]
                return True
        return False


# ==========================================
# Terminal Interface & Menu Execution Loop
# ==========================================
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    # Enable ANSI escape text coloring on Windows platforms natively
    if os.name == 'nt':
        os.system('')

    engine = TaskEngine()
    
    while True:
        clear_screen()
        print("\033[95m====================================================================\033[0m")
        print("  WHERE DATA MEETS INTELLIGENCE  │  CORE TASK MANAGEMENT CONTROLLER ")
        print("\033[95m====================================================================\033[0m")
        
        engine.display_board()

        print(" [A] Add Task   [U] Update Status/Title   [D] Delete Task   [Q] Quit Application")
        choice = input("\nSelect command action flag: ").strip().upper()

        if choice == 'A':
            print("\n📝 CREATE NEW TASK")
            title = input("Enter Task Title: ").strip()
            category = input("Enter Category (Leave empty for 'General'): ").strip() or "General"
            if title:
                new_id = engine.create_task(title, category)
                print(f"✔️ Task #{new_id} appended successfully!")
            else:
                print("❌ Task title cannot be blank.")
            input("\nPress Enter to return to board...")

        elif choice == 'U':
            print("\n🔄 UPDATE EXISTENT TASK")
            try:
                t_id = int(input("Target Task ID: "))
                print("\nWhat are we modifying? [1] Title  [2] Progress Status  [3] Category")
                mod_type = input("Selection: ").strip()
                
                if mod_type == '1':
                    new_title = input("New Title: ").strip()
                    if engine.update_task(t_id, title=new_title):
                        print("✔️ Title updated.")
                elif mod_type == '2':
                    print("Select Status: [1] PENDING  [2] IN_PROGRESS  [3] COMPLETED")
                    status_map = {'1': 'PENDING', '2': 'IN_PROGRESS', '3': 'COMPLETED'}
                    s_choice = input("Selection: ").strip()
                    if s_choice in status_map:
                        engine.update_task(t_id, status=status_map[s_choice])
                        print("✔️ Status state synchronized.")
                elif mod_type == '3':
                    new_cat = input("New Category Name: ").strip()
                    if engine.update_task(t_id, category=new_cat):
                        print("✔️ Category mapped.")
            except ValueError:
                print("❌ Invalid entry numerical formatting requirements failed.")
            input("\nPress Enter to return to board...")

        elif choice == 'D':
            print("\n🗑️ PURGE TASK REGISTRY")
            try:
                t_id = int(input("Target Task ID to permanently remove: "))
                confirm = input(f"Are you completely sure you want to drop task #{t_id}? (y/N): ").strip().lower()
                if confirm == 'y':
                    if engine.delete_task(t_id):
                        print(f"✔️ Task #{t_id} dropped out of memory lists.")
                    else:
                        print("❌ Task ID target reference not discovered on list records.")
            except ValueError:
                print("❌ Processing error - Valid integer index key required.")
            input("\nPress Enter to return to board...")

        elif choice == 'Q':
            print("\nExiting Task Engine environment safely. Goodbye!\n")
            sys.exit(0)

if __name__ == "__main__":
    main()