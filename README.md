#  Smart File Organizer

A simple Python automation tool that automatically organizes files into categorized folders based on their file extensions.

This project was built as part of my **Python Automation Portfolio** to demonstrate practical file management and automation using Python.

---

##  Features

* Automatically scans files from a source folder.
* Detects file types using their extensions.
* Creates folders automatically if they don't exist.
* Organizes files into categories such as:

  * Images
  * PDFs
  * Documents
  * Music
  * Videos
  * CSV Files
  * Text Files
  * Python Files
  * Presentations
  * Others (unknown file types)
* Displays a summary of all organized files.
* Uses only Python's standard library (no external dependencies).

---

##  Technologies Used

* Python 3
* pathlib
* shutil

---

##  Project Structure

```
Project-01-Smart-File-Organizer/

├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── sample_files/
├── output/
```

---


##  How to Run

1. Clone the repository.

2. Open the project folder.

3. Place the files you want to organize inside the `sample_files` folder.

4. Run the program:

```bash
python main.py
```

5. Organized files will be copied into the `output` folder.

---

##  Example Output

```
=============================================
        SMART FILE ORGANIZER
=============================================

✓ app.apk              → Others
✓ data.csv             → CSV Files
✓ game.exe             → Others
✓ hello.txt            → Text Files
✓ image1.png           → Images
✓ image2.jpg           → Images
✓ movie.mov            → Others
✓ music.mp3            → Music
✓ project.pptx         → Presentations
✓ report.docx          → Documents
✓ resume.pdf           → PDFs
✓ script.py            → Python Files
✓ song.mp4             → Videos

---------------------------------------------
Organization Complete
---------------------------------------------
Total Files Organized : 13

Summary

Others             : 3
CSV Files          : 1
Text Files         : 1
Images             : 2
Music              : 1
Presentations      : 1
Documents          : 1
PDFs               : 1
Python Files       : 1
Videos             : 1
---------------------------------------------
Thank you for using Smart File Organizer!
```

---

##  Supported File Types

| Extension | Category      |
| --------- | ------------- |
| .jpg      | Images        |
| .jpeg     | Images        |
| .png      | Images        |
| .pdf      | PDFs          |
| .docx     | Documents     |
| .csv      | CSV Files     |
| .txt      | Text Files    |
| .mp3      | Music         |
| .wav      | Music         |
| .mp4      | Videos        |
| .mkv      | Videos        |
| .pptx     | Presentations |
| Others    | Others        |

---

##  Future Improvements

* Drag and Drop support
* GUI version using Tkinter or CustomTkinter
* Organize real Downloads folder
* Logging support
* Automatic duplicate detection
* Date-based organization

---

##  Author

Pranavkumar Panjabi

