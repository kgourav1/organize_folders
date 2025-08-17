import os
import shutil
import sys

def organize_folder(folder_path):
    if not os.path.isdir(folder_path):
        print("❌ Invalid folder path!")
        return

    print(f"\n📂 Organizing folder: {folder_path}\n")

    # Predefined categories
    categories = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".webp"],
        "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
        "Documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".odt", ".ods"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
        "Audio": [".mp3", ".wav", ".aac", ".ogg", ".flac", ".m4a"],
        "Programs": [".exe", ".msi", ".bat", ".sh", ".apk", ".deb", ".pkg"],
        "Code": [".py", ".js", ".java", ".cpp", ".c", ".html", ".css", ".json", ".sql", ".php"],
    }

    # Create base category folders if not present
    for folder in categories.keys():
        os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

    file_sizes = []

    # Process each file
    for item in os.listdir(folder_path):
        item_path = os.path.join(folder_path, item)

        if os.path.isfile(item_path) and item != "largest_files.txt":
            ext = os.path.splitext(item)[1].lower()
            moved = False

            for category, exts in categories.items():
                if ext in exts:
                    dest_folder = os.path.join(folder_path, category)
                    shutil.move(item_path, os.path.join(dest_folder, item))
                    print(f"📁 Moved '{item}' → {category}")
                    moved = True
                    break

            if not moved:
                # Auto-create new folder based on extension
                if ext:
                    new_folder = ext[1:].upper() + "_Files"  # e.g., ".psd" → "PSD_Files"
                else:
                    new_folder = "NoExtension_Files"

                dest_folder = os.path.join(folder_path, new_folder)
                os.makedirs(dest_folder, exist_ok=True)
                shutil.move(item_path, os.path.join(dest_folder, item))
                print(f"📁 Moved '{item}' → {new_folder}")
                category = new_folder
            else:
                category = category

            size = os.path.getsize(os.path.join(dest_folder, item))
            file_sizes.append((size, item, category))

    # Remove any empty folders
    for folder in os.listdir(folder_path):
        folder_path_check = os.path.join(folder_path, folder)
        if os.path.isdir(folder_path_check) and not os.listdir(folder_path_check):
            os.rmdir(folder_path_check)
            print(f"🗑️ Removed empty folder '{folder}'")

    # Sort files by size (descending)
    file_sizes.sort(reverse=True, key=lambda x: x[0])

    # Save top 50 largest files
    report_path = os.path.join(folder_path, "largest_files.txt")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("Top 50 Largest Files\n")
        f.write("="*50 + "\n\n")
        for i, (size, name, folder) in enumerate(file_sizes[:50], 1):
            size_mb = size / (1024*1024)
            f.write(f"{i}. {name} ({size_mb:.2f} MB) --> {folder}\n")

    print("\n✅ Organization complete!")
    print(f"📑 Largest files report saved as: {report_path}\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        folder = input("Enter the folder path to organize: ").strip()
    else:
        folder = sys.argv[1]

    organize_folder(folder)

    # Keep terminal open
    input("\nPress ENTER to exit...")
