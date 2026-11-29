import os
import shutil

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Code": [".py", ".html", ".js"],
}


def get_category(filename):
    """Return the category for a file based on its extension."""
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def create_demo_files(folder):
    """Create sample files so the tool can be demonstrated."""
    os.makedirs(folder, exist_ok=True)
    names = ["photo1.jpg", "photo2.png", "notes.txt", "report.pdf",
             "song.mp3", "clip.mp4", "script.py", "data.xyz"]
    for name in names:
        with open(os.path.join(folder, name), "w") as f:
            f.write("demo")
    print(f"Created {len(names)} demo files in '{folder}'")


def organize_folder(folder):
    """Move each file into a sub-folder based on its category."""
    if not os.path.isdir(folder):
        raise FileNotFoundError(f"Folder not found: {folder}")
    moved = 0
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            category = get_category(name)
            target_dir = os.path.join(folder, category)
            os.makedirs(target_dir, exist_ok=True)
            shutil.move(path, os.path.join(target_dir, name))
            print(f"Moved {name} -> {category}/")
            moved += 1
    return moved


def main():
    print("--- File Organizer ---")
    print("1. Create demo files and organize them")
    print("2. Organize my own folder")
    choice = input("Choose 1 or 2: ").strip()
    try:
        if choice == "1":
            folder = "demo_files"
            create_demo_files(folder)
        elif choice == "2":
            folder = input("Enter folder path: ").strip()
        else:
            print("Invalid choice.")
            return
        count = organize_folder(folder)
        print(f"Done. {count} file(s) organized.")
    except FileNotFoundError as e:
        print(e)
    except PermissionError:
        print("Permission denied for this folder.")


if __name__ == "__main__":
    main()
