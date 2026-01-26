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

if __name__ == "__main__":
    save_note()
