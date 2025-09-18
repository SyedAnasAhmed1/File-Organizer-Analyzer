import os
import shutil
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ==============================
# Configuration
# ==============================
FOLDER_MAP = {
    "csv": "CSV Files",
    "py": "Python Files",
    "txt": "Text Files",
    "jpg": "Image Files",
    "jpeg": "Image Files",
    "png": "Image Files",
    "xlsx": "Excel Files",
    "docx": "Word Files",
    "pdf": "PDF Files"
}
LOG_COLUMNS = ["File Name", "Extension", "Old Path", "New Path", "Size (KB)", "Last Modified", "Date Moved"]

# ==============================
# Core Functions
# ==============================
def organize_files(base_path):
    log_data = []

    for file in os.listdir(base_path):
        file_path = os.path.join(base_path, file)

        if os.path.isfile(file_path):  # Ignore folders
            ext = file.split(".")[-1].lower() if "." in file else "no_ext"
            folder_name = FOLDER_MAP.get(ext, "Others")

            # Create folder only if needed
            dest_folder = os.path.join(base_path, folder_name)
            if not os.path.exists(dest_folder):
                os.makedirs(dest_folder)

            # Build destination path
            dest_path = os.path.join(dest_folder, file)

            # Handle duplicates
            count = 1
            while os.path.exists(dest_path):
                name, extension = os.path.splitext(file)
                new_file = f"{name}_{count}{extension}"
                dest_path = os.path.join(dest_folder, new_file)
                count += 1

            try:
                shutil.move(file_path, dest_path)

                file_size = round(os.path.getsize(dest_path) / 1024, 2)  # in KB
                last_modified = datetime.fromtimestamp(os.path.getmtime(dest_path)).strftime("%Y-%m-%d %H:%M:%S")

                log_data.append([
                    file,
                    ext,
                    file_path,
                    dest_path,
                    file_size,
                    last_modified,
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                ])
            except Exception as e:
                print(f"[ERROR] Could not move {file}: {e}")

    return pd.DataFrame(log_data, columns=LOG_COLUMNS)


def analyze_data(df):
    if df.empty:
        print("\n[INFO] No files moved.")
        return

    print("\n📊 Summary Report:")
    print(df.groupby("Extension")["File Name"].count())

    print("\n💾 Storage Used by File Type (KB):")
    print(df.groupby("Extension")["Size (KB)"].sum().sort_values(ascending=False))

    print("\n🔥 Top 5 Largest Files:")
    print(df.sort_values("Size (KB)", ascending=False)[["File Name", "Size (KB)", "Extension"]].head())

    # Plot file count by type
    df["Extension"].value_counts().plot(kind="bar", title="File Count by Type")
    plt.xlabel("File Type")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

    # Plot storage usage
    df.groupby("Extension")["Size (KB)"].sum().plot(kind="pie", autopct="%1.1f%%", title="Storage Usage by Type")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()


# ==============================
# Main
# ==============================
def main():
    base_path = input("Enter the folder path you want to organize: ").strip('"')

    if not os.path.exists(base_path):
        print("[ERROR] Path does not exist.")
        return

    print("\n[INFO] Organizing files...")
    df = organize_files(base_path)

    analyze_data(df)


if __name__ == "__main__":
    main()
