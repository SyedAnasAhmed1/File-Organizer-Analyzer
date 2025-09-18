# 📂 File Organizer & Analyzer

A Python automation + data analysis project that organizes files in a given directory into categorized folders and provides insights into file distribution, storage usage, and largest files.

This project is perfect for **data science students** to showcase automation, data wrangling, and visualization skills.

---

## 🚀 Features

* ✅ Automatically organizes files by type into folders.
* ✅ Creates folders **only when files exist** (no empty folders).
* ✅ Handles **duplicate filenames** safely (`file_1.txt`, `file_2.txt`, …).
* ✅ Provides a **summary report** in terminal:

  * File count per type
  * Storage usage per type
  * Top N largest files
* ✅ **Visualizes results** with bar and pie charts (interactive).
* ✅ Supports multiple file types: `csv`, `py`, `txt`, `jpg`, `jpeg`, `png`, `xlsx`, `docx`, `pdf`, and more.
* ✅ Keeps everything **in memory** (no log files written).

---

## 📊 Example Output

### Summary Report

```
📊 Summary Report:
Extension
jpeg    10
docx     6
xlsx     4
csv      2
txt      1
py       1
Name: File Name, dtype: int64

💾 Storage Used by File Type (KB):
Extension
jpeg    14500.32
docx     8230.45
xlsx     5570.12
csv       850.77
txt        98.42
py         45.11
Name: Size (KB), dtype: float64

🔥 Top 5 Largest Files:
       File Name   Size (KB) Extension
3   report.docx     2048.55     docx
8   data.xlsx      1870.12     xlsx
12  photo.jpeg     1520.77     jpeg
5   summary.docx   1400.44     docx
7   chart.png      1320.32     jpeg
```

### Visualization

📊 File count by type
📈 Storage usage by type

(Example chart:)
![Pie Chart Example](./assets/storage_usage_example.png)

---

## 🛠 Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/your-username/file-organizer-analyzer.git
   cd file-organizer-analyzer
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

Run the script:

```bash
python organizer.py
```

Enter the folder path when prompted:

```
Enter the folder path you want to organize: "C:\Users\Anas\Videos\Practice"
```

The script will:

* Organize files into categorized folders.
* Print a summary report.
* Show interactive bar & pie charts.

---

## 📦 Requirements

* Python 3.8+
* pandas
* matplotlib

(Already included in `requirements.txt`)

---

## 💡 Future Enhancements

* Add **argparse CLI options** (e.g., `--path`, `--top N`).
* Export analysis report to **Excel/HTML**.
* GUI interface (Tkinter / PySimpleGUI).
* Schedule auto-run (Task Scheduler / cron).

---

## 👨‍💻 Author

**Syed Anas Ahmed**


📧 syedanasahmed7@gmail.com                                                                                                                                                                                                                                      
🌐 https://www.linkedin.com/in/syed-anas-ahmed-9932b626a

---
