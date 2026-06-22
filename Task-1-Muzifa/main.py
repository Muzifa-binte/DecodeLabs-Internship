"""
DecodeLabs Industrial Training Kit
Project 1: The To-Do List Engine
Batch: 2026
"""

def main():
    # STORAGE LAYER: Memory pointer initialized on Stack, dynamic array built on Heap
    my_tasks = []
    
    print("=========================================")
    print("   DECODELABS BACKEND ENGINE ACTIVATED   ")
    print("=========================================")
    
    while True:
        # DISPLAY LAYER: User Interface Bound
        print("\n--- MAIN MENU ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit Engine")
        
        # INPUT LAYER: Capture user choice and clean whitespace
        choice = input("Select operation code (1-3): ").strip()
        
        # PROCESS LAYER: Execute system logic based on standard IPO architectural design
        if choice == "1":
            task_name = input("Enter task description: ").strip()
            
            if task_name:
                # Structure data like a relational database table row (Dictionary)
                # Primary Key 'id' mapped to list placement logic
                task_entry = {
                    "id": len(my_tasks) + 1,
                    "task": task_name
                }
                
                # Amortized O(1) Memory Append to the dynamic array container
                my_tasks.append(task_entry) 
                print(f" -> Success: '{task_name}' committed to memory heap.")
            else:
                print(" -> Error: Task payload cannot be empty.")
                
        elif choice == "2":
            # READ OPERATION: Creating a temporary iterator view of system state
            if not my_tasks:
                print("\n[Database State: Empty]")
            else:
                print("\n==============================")
                print("    CURRENT IN-MEMORY DATA    ")
                print("==============================")
                
                # Professional Iterator Protocol using enumerate() 
                for index, task_item in enumerate(my_tasks, start=1):
                    print(f"[{index}] ID: {task_item['id']} | Task: {task_item['task']}")
                    
                print("==============================")
                
        elif choice == "3":
            print("\nTerminating backend process... Volatile RAM will clear.")
            break
            
        else:
            print(" -> Error: Unrecognized opcode. Please choose a valid command (1-3).")

if __name__ == "__main__":
    main()