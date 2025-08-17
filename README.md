# 📂 Folder Organizer

A simple yet powerful **Python script** to organize any folder automatically.  
It categorizes files into predefined folders (like Images, Videos, Documents, etc.),  
creates new folders for unknown file types, and also generates a report of the **Top 50 largest files**.

---

## 🚀 Features

- ✅ Organizes files by **type** into category folders
- ✅ **Auto-detects new file types** and creates folders dynamically
- ✅ Generates a `largest_files.txt` report with **Top 50 largest files**
- ✅ Removes **empty folders** after organizing
- ✅ Prints **real-time logs** of all actions (moved files, deleted empty folders)
- ✅ Works on **Windows, macOS, and Linux**
- ✅ Keeps terminal open until you press Enter

---

## 📦 Categories

The script organizes files into these predefined folders:

- **Images** → `.jpg, .jpeg, .png, .gif, .bmp, .tiff, .svg, .webp`
- **Videos** → `.mp4, .mkv, .avi, .mov, .wmv, .flv, .webm`
- **Documents** → `.pdf, .doc, .docx, .xls, .xlsx, .ppt, .pptx, .txt, .odt, .ods`
- **Archives** → `.zip, .rar, .7z, .tar, .gz, .bz2`
- **Audio** → `.mp3, .wav, .aac, .ogg, .flac, .m4a`
- **Programs** → `.exe, .msi, .bat, .sh, .apk, .deb, .pkg`
- **Code** → `.py, .js, .java, .cpp, .c, .html, .css, .json, .sql, .php`
- **Others** → Any new file type (folder auto-created like `PSD_Files` for `.psd`)

---

## 📑 Output

After running, the script generates a file named **`largest_files.txt`**  
inside the selected folder containing details of the top 50 largest files:

```
Top 50 Largest Files
==================================================

1. big_movie.mkv (1450.32 MB) --> Videos
2. dataset.zip (650.21 MB) --> Archives
3. design.psd (240.75 MB) --> PSD_Files
...
```

---

## ⚡ Usage

### 1. Clone or Download the Script

```bash
git clone https://github.com/yourusername/folder-organizer.git
cd folder-organizer
```

### 2. Run the Script

```bash
python organize.py "C:\Users\YourName\Downloads"
```

Or simply run without arguments:

```bash
python organize.py
```

It will then **ask you for the folder path**.

---

## 🛠 Example Run

```
📂 Organizing folder: C:\Users\YourName\Downloads

📁 Moved 'photo.png' → Images
📁 Moved 'resume.docx' → Documents
📁 Moved 'video.mp4' → Videos
📁 Moved 'archive.zip' → Archives
📁 Moved 'design.psd' → PSD_Files
🗑️ Removed empty folder 'Old_Folder'

✅ Organization complete!
📑 Largest files report saved as: C:\Users\YourName\Downloads\largest_files.txt
```

---

## 🔮 Future Improvements

- Recursive organization inside **subfolders**
- Option to **undo last operation**
- GUI-based drag-and-drop interface

---

## 👨‍💻 Author

**Kumar Gourav**  
📌 Passionate developer, coder, and teacher

---

⭐ If you like this project, consider giving it a **star** on GitHub!
