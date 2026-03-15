# Downloads Organizer (Python)

A small Python automation script that keeps your **Downloads folder clean and organized**.
The script scans your Downloads directory, detects file types such as images or documents, and automatically moves them into categorized folders. If a folder does not exist, the script creates it automatically.

This project was built as a beginner automation exercise using Python’s built-in file management libraries.

---

## Technologies Used

* Python 3
* `os` module for file system operations
* `shutil` module for moving files

Both libraries are part of Python’s standard library, so no external packages are required.

---

## Supported File Types

The script categorizes files based on their extensions using the following dictionary:

```python
types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"]
}
```

---

## Platform Support

Currently, the script is designed to work on **Windows**, since it uses the Windows-style Downloads directory path.
