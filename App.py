def save_note():
    try:
        note = input("Enter your note: ")
        # Append the note to the file rather than overwriting it
        with open("note.txt", "a") as file:
            file.write(note + "\n")  # Add newline for separation between notes
        print("Note saved successfully!")
    except Exception as e:
        print(f"Error saving note: {e}")

if __name__ == "__main__":
    save_note()

