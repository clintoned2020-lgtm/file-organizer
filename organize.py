import os
import shutil

# Point to the Downloads shortcut we linked earlier
TARGET_DIR = os.path.expanduser("~/downloads")

# Define folders and their matching file extensions
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".csv", ".md"],
    "Audio_Video": [".mp3", ".wav", ".mp4", ".mkv", ".mov"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Installers": [".apk", ".deb", ".exe"]
}

def organize_files():
    if not os.path.exists(TARGET_DIR):
        print(f"Error: {TARGET_DIR} not found. Did you run termux-setup-storage?")
        return

    moved_count = 0

    for filename in os.listdir(TARGET_DIR):
        file_path = os.path.join(TARGET_DIR, filename)

        # Skip folders and hidden files
        if os.path.isdir(file_path) or filename.startswith("."):
            continue

        # Get lowercase file extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Match extension to a category
        for folder_name, extensions in CATEGORIES.items():
            if ext in extensions:
                dest_folder = os.path.join(TARGET_DIR, folder_name)
                os.makedirs(dest_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(dest_folder, filename))
                print(f"Moved: {filename} -> {folder_name}/")
                moved_count += 1
                break

    print(f"\nDone! Organized {moved_count} files.")

if __name__ == "__main__":
    organize_files()
