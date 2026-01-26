from datetime import datetime

def save_note():
    try:
        note = input("Enter your note: ").strip()
        if not note:
            print("Note cannot be empty.")
            return

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("note.txt", "a", encoding="utf-8") as file:
            file.write(f"[{timestamp}] {note}\n")

        print("Note saved successfully!")
    except Exception as e:
        print(f"Error saving note: {e}")

def view_notes():
    try:
        with open("note.txt", "r", encoding="utf-8") as file:
            notes = file.readlines()
            if notes:
                print("\nSaved Notes:")
                print("".join(notes))
            else:
                print("No notes found.")
    except FileNotFoundError:
        print("No notes file found. Start by saving a note.")

if __name__ == "__main__":
    action = input("Choose an action: (1) Save a note (2) View notes: ").strip()
    if action == "1":
        save_note()
    elif action == "2":
        view_notes()
    else:
        print("Invalid option.")
