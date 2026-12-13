import argparse
import os
import shutil
from datetime import datetime

TARGET_DIR = os.path.expanduser("~/downloads")

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".csv", ".md"],
    "Audio_Video": [".mp3", ".wav", ".mp4", ".mkv", ".mov"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Installers": [".apk", ".deb", ".exe"],
}


def organize_files(dry_run=False, by_date=False):
    if not os.path.exists(TARGET_DIR):
        print(f"Error: {TARGET_DIR} not found.")
        return

    if dry_run:
        print("--- DRY RUN MODE: No files will be moved ---\n")

    moved_count = 0

    for filename in os.listdir(TARGET_DIR):
        file_path = os.path.join(TARGET_DIR, filename)

        if os.path.isdir(file_path) or filename.startswith("."):
            continue

        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        for folder_name, extensions in CATEGORIES.items():
            if ext in extensions:
                # Optional YYYY-MM subfolder based on file modification date
                if by_date:
                    mtime = os.path.getmtime(file_path)
                    date_folder = datetime.fromtimestamp(mtime).strftime(
                        "%Y-%m"
                    )
                    dest_folder = os.path.join(
                        TARGET_DIR, folder_name, date_folder
                    )
                    display_dest = f"{folder_name}/{date_folder}/"
                else:
                    dest_folder = os.path.join(TARGET_DIR, folder_name)
                    display_dest = f"{folder_name}/"

                if dry_run:
                    print(f"[Preview] {filename} -> {display_dest}")
                else:
                    os.makedirs(dest_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(dest_folder, filename))
                    print(f"Moved: {filename} -> {display_dest}")

                moved_count += 1
                break

    action = "Would organize" if dry_run else "Organized"
    print(f"\nDone! {action} {moved_count} files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Organize files in your Downloads folder."
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Preview changes without moving"
    )
    parser.add_argument(
        "--by-date", action="store_true", help="Sort into YYYY-MM subfolders"
    )
    args = parser.parse_args()

    organize_files(dry_run=args.dry_run, by_date=args.by_date)

