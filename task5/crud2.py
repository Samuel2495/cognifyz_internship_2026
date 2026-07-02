import os
import sys
import json
from datetime import datetime

DB_FILE = "tasks_db.json"

# ==========================================
# Step 1: Define the Task Model Class
# ==========================================
class Task:
    def __init__(self, task_id: int, title: str, category: str, status: str = "PENDING", created_at: str = None):
        self.id = task_id
        self.title = title
        self.category = category.upper()
        self.status = status
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M")

    def update_details(self, title: str = None, status: str = None, category: str = None):
        if title:
            self.title = title
        if category:
            self.category = category.upper()
        if status:
            clean_status = status.upper().replace(" ", "_")
            if clean_status in ["PENDING", "IN_PROGRESS", "COMPLETED"]:
                self.status = clean_status

    def to_dict(self):
        """Converts object instance data to a dictionary for simple JSON mapping serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "category": self.category,
            "status": self.status,
            "created_at": self.created_at
        }


# ==========================================
# Core Persistent CRUD Engine
# ==========================================
class TaskEngine:
    def __init__(self):
        self.tasks = []
        self.counter = 1
        self.load_from_file()  # Auto load database configurations on initialization

    # --- STEP 1 & 2: PERSISTENCE & EXCEPTION ERROR HANDLING ---
    def load_from_file(self):
        """Loads task profiles from local storage file, handles corruption gracefully."""
        if not os.path.exists(DB_FILE):
            # File doesn't exist yet: initialize with safe baseline states
            self.tasks = []
            self.counter = 1
            self.save_to_file()
            return

        try:
            with open(DB_FILE, "r") as file:
                data = json.load(file)
                self.tasks = []
                for item in data.get("tasks", []):
                    task_obj = Task(
                        task_id=item["id"],
                        title=item["title"],
                        category=item["category"],
                        status=item["status"],
                        created_at=item["created_at"]
                    )
                    self.tasks.append(task_obj)
                self.counter = data.get("counter", 1)
        except (json.JSONDecodeError, KeyError, PermissionError) as e:
            # Step 2: Handle data file corruption or access permissions flags safely
            print(f"\n⚠️ Storage Warning: Database file read error encountered ({type(e).__name__}).")
            print("Resetting local active runtime buffer variables to prevent memory fault cascades.")
            self.tasks = []
            self.counter = 1

    def save_to_file(self):
        """Commits all active memory records cleanly down into local database files."""
        try:
            payload = {
                "counter": self.counter,
                "tasks": [t.to_dict() for t in self.tasks]
            }
            with open(DB_FILE, "w") as file:
                json.dump(payload, file, indent=4)
        except IOError as e:
            print(f"\n❌ High-level write-access fault block triggered: {e}")

    # --- CRUD ACTIONS (Autosync wrapped) ---
    def create_task(self, title: str, category: str = "General") -> int:
        new_task = Task(self.counter, title, category)
        self.tasks.append(new_task)
        self.counter += 1
        self.save_to_file()  # Save on every modification state shift
        return new_task.id

    def display_board(self):
        CYAN, GREEN, YELLOW, RESET = "\033[96m", "\033[92m", "\033[93m", "\033[0m"
        STATUS_COLORS = {"PENDING": YELLOW, "IN_PROGRESS": CYAN, "COMPLETED": GREEN}

        if not self.tasks:
            print("\n ℹ️ No active storage tasks available. Choose [A] to populate records.")
            return

        print(f"\n{'─'*85}")
        print(f"{'ID':<5} │ {'TASK TITLE':<35} │ {'CATEGORY':<12} │ {'STATUS':<15} │ {'CREATED'}")
        print(f"{'─'*85}")

        for t in self.tasks:
            col = STATUS_COLORS.get(t.status, RESET)
            status_str = f"{col}● {t.status:<12}{RESET}"
            title_truncated = t.title[:33] + "..." if len(t.title) > 35 else t.title
            print(f"{t.id:<5} │ {title_truncated:<35} │ {t.category:<12} │ {status_str} │ {t.created_at}")
        print(f"{'─'*85}\n")

    def update_task(self, task_id: int, **kwargs) -> bool:
        for t in self.tasks:
            if t.id == task_id:
                t.update_details(**kwargs)
                self.save_to_file()
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        for i, t in enumerate(self.tasks):
            if t.id == task_id:
                del self.tasks[i]
                self.save_to_file()
                return True
        return False


# ==========================================
# Interface Application Execution Loop
# ==========================================
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    if os.name == 'nt':
        os.system('')

    engine = TaskEngine()
    
    while True:
        clear_screen()
        print("\033[95m====================================================================\033[0m")
        print("  WHERE DATA MEETS INTELLIGENCE  │  PERSISTENT CRUD DATA ARCHIVE   ")
        print("\033[95m====================================================================\033[0m")
        
        engine.display_board()

        print(" [A] Add Task   [U] Update Records   [D] Delete Task   [Q] Quit System")
        choice = input("\nSelect command action flag: ").strip().upper()

        if choice == 'A':
            print("\n📝 CREATE NEW PERSISTENT RECORD")
            title = input("Enter Task Title: ").strip()
            category = input("Enter Category (Default: 'General'): ").strip() or "General"
            if title:
                new_id = engine.create_task(title, category)
                print(f"✔️ Task #{new_id} written cleanly to {DB_FILE}!")
            else:
                print("❌ Cancelled - Title fields cannot remain null types.")
            input("\nPress Enter to reload active system state...")

        elif choice == 'U':
            print("\n🔄 SYNC/MODIFY EXISTENT TASK RECORD")
            try:
                t_id = int(input("Target Task ID: "))
                print("\nWhat are we modifying? [1] Title  [2] Progress Status  [3] Category")
                mod_type = input("Selection: ").strip()
                
                if mod_type == '1':
                    new_title = input("New Title: ").strip()
                    if engine.update_task(t_id, title=new_title): print("✔️ Title updated.")
                elif mod_type == '2':
                    print("Select Status: [1] PENDING  [2] IN_PROGRESS  [3] COMPLETED")
                    status_map = {'1': 'PENDING', '2': 'IN_PROGRESS', '3': 'COMPLETED'}
                    s_choice = input("Selection: ").strip()
                    if s_choice in status_map and engine.update_task(t_id, status=status_map[s_choice]):
                        print("✔️ Status state structural rewrite committed successfully.")
                elif mod_type == '3':
                    new_cat = input("New Category Name: ").strip()
                    if engine.update_task(t_id, category=new_cat): print("✔️ Category updated.")
            except ValueError:
                print("❌ Formatting structural error encountered.")
            input("\nPress Enter to reload active system state...")

        elif choice == 'D':
            print("\n🗑️ PURGE PERMANENT RUNTIME RECORD")
            try:
                t_id = int(input("Target Task ID to drop from disk storage: "))
                confirm = input(f"Are you completely sure you want to drop task #{t_id}? (y/N): ").strip().lower()
                if confirm == 'y':
                    if engine.delete_task(t_id):
                        print(f"✔️ Records matching ID #{t_id} dropped completely out of {DB_FILE}.")
                    else:
                        print("❌ Specified index tracking footprint not discovered.")
            except ValueError:
                print("❌ Operational structural failure - integer expected.")
            input("\nPress Enter to reload active system state...")

        elif choice == 'Q':
            print("\nExiting Task Storage Engine environment safely. Database saved file synced.\n")
            sys.exit(0)

if __name__ == "__main__":
    main()