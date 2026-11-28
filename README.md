# 📁 File Handling — Streamlit File Manager

A clean, modern web interface for basic file handling in Python. Create, read, update and delete text files straight from your browser, built with **Python**, **pathlib** and **Streamlit**.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)

<img width="1916" height="907" alt="image" src="https://github.com/user-attachments/assets/dff15ccf-37a8-4a86-8c00-45f958b6531a" />


---

## ✨ Features

- 🏠 **Dashboard**: see total files, total size, last modified file and a table of everything stored
- ➕ **Create**: make a new file with custom content (duplicate names are blocked)
- 📖 **Read**: view file content in the browser and download it
- ✏️ **Update**: rename a file, append new content, or overwrite it completely
- 🗑️ **Delete**: remove a file, with a confirmation checkbox to prevent accidents
- 🔒 **Safe by design**: all files live inside a dedicated `my_files/` folder, and file names are sanitised so paths like `../` can't escape it
- 🎨 **Custom UI**: gradient hero banner, stat cards, hover effects and styled buttons

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| `pathlib` | File and path operations |
| Streamlit | Web UI framework |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/anikettanwar873-byte/File_Handling.git
cd File_Handling
```

### 2. (Optional) Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

The app opens automatically at `http://localhost:8501`.

---

## 📖 How to Use

| Page | What it does |
|------|--------------|
| **Dashboard** | Overview of your files and storage stats |
| **Create** | Enter a file name and content, then click *Create File* |
| **Read** | Select a file to preview its content or download it |
| **Update** | Choose *Rename*, *Append* or *Overwrite* from the tabs |
| **Delete** | Select a file, tick the confirmation box, then delete |

---

## 📂 Project Structure

```
File_Handling/
├── app.py              # Streamlit application
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── my_files/           # Created automatically, stores your files
```

---

## 🧠 What I Learned

- File handling in Python: creating, reading, appending, overwriting, renaming and deleting files
- Working with `pathlib` and handling errors with `try/except`
- Building interactive UIs with Streamlit (forms, tabs, session state, custom CSS)
- Basic input sanitisation to keep file operations safe

---

## 🔮 Future Improvements

- [ ] Search and filter files
- [ ] Support for folders and nested directories
- [ ] File upload from the user's computer
- [ ] Dark / light theme toggle
- [ ] Syntax highlighting based on file type

---

## 🤝 Contributing

Suggestions, issues and feature requests are welcome. Feel free to open an issue or submit a pull request.

---

## 👤 Author

**Aniket Tanwar**

- GitHub: [@anikettanwar873-byte](https://github.com/anikettanwar873-byte)
- LinkedIn: [Aniket Tanwar](https://www.linkedin.com/in/aniket-tanwar-795952404)

⭐ If you found this project useful, consider giving it a star!
