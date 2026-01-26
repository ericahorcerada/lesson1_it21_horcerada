def save_note():
    note = input("Enter your note: ")
    with open("note.txt", "w") as file:
        file.write(note)
    print("Note saved!")

if __name__ == "__main__":
    save_note()
