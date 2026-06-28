from pathlib import Path
import shutil


file_categories = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".csv": "CSV Files",
    ".txt": "Text Files",
    ".mp3": "Music",
    ".wav": "Music",
    ".pdf": "PDFs",
    ".docx": "Documents",
    ".py": "Python Files",
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".pptx": "Presentations",
}


def organize_files():

    source_folder = Path("sample_files")
    source_files = source_folder.iterdir()

    summary = {}
    total_files = 0

    print("=" * 45)
    print("        SMART FILE ORGANIZER")
    print("=" * 45)
    print()

    for file in source_files:

        extension = file.suffix.lower()
        category = file_categories.get(extension, "Others")

        summary[category] = summary.get(category, 0) + 1

        destination_folder = Path("output") / category
        destination_folder.mkdir(parents=True, exist_ok=True)

        destination_file = destination_folder / file.name
        shutil.copy2(file, destination_file)

        total_files += 1

        print(f"✓ {file.name:<20} → {category}")

    print("\n" + "-" * 45)
    print("Organization Complete")
    print("-" * 45)
    print(f"Total Files Organized : {total_files}")

    print("\nSummary\n")

    for category, count in summary.items():
        print(f"{category:<18} : {count}")

    print("-" * 45)
    print("Thank you for using Smart File Organizer!")


def main():
    organize_files()

if __name__ == "__main__":
    main()