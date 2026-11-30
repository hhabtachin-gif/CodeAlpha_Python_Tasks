"""Task 3: Task Automation - organize files in a folder into subfolders by type."""
import os
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".m4a"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".java"],
}


def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
    return "Others"


def organize(folder, dry_run=True):
    moved = 0
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            continue
        category = get_category(name)
        target_dir = os.path.join(folder, category)
        if dry_run:
            print(f"[Preview] {name} -> {category}/")
        else:
            os.makedirs(target_dir, exist_ok=True)
            shutil.move(path, os.path.join(target_dir, name))
            print(f"Moved {name} -> {category}/")
        moved += 1
    print(f"\n{moved} file(s) {'would be moved' if dry_run else 'moved'}.")


def main():
    print("=== FILE ORGANIZER (Task Automation) ===")
    folder = input("Enter the folder path to organize: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("That folder does not exist.")
        return

    print("\nPreview of what will happen:\n")
    organize(folder, dry_run=True)

    confirm = input("\nProceed and move the files? (y/n): ").strip().lower()
    if confirm == "y":
        organize(folder, dry_run=False)
    else:
        print("Cancelled. No files were moved.")


if __name__ == "__main__":
    main()
