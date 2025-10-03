# File Organizer by Categories

This project is an **automatic file organizer** written in Python.  
The idea is simple: you specify which folder you want to organize, and the program sorts the files into subfolders based on their extension (images, documents, videos, etc.).

---

## 🚀 Features

- Classifies files into the following categories:
  - **Images**: jpg, jpeg, png, gif, webp
  - **Documents**: pdf, doc, docx, xls, xlsx, txt
  - **Videos**: mp4, mkv, avi, mov
  - **Audio**: mp3, wav, flac
  - **Compressed**: zip, rar, 7z
  - **Others**: anything that doesn’t fit into the categories above
- **Simulation mode (`--dry-run`)**: shows what it would do without moving anything.
- Automatically creates destination folders if they don’t exist.
- Handles **duplicate files** by adding a number (e.g., `file (1).pdf`).
- Prints a summary at the end with the number of files per category.

---

## 📦 Requirements

- Python 3.x installed on your system.
- No external libraries needed: it only uses standard modules (`os`, `shutil`, `argparse`).

---

## ⚙️ Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/Nahuel1819/organizador-archivos.git
   cd organizador-archivos
---
## 🌍 Español
Para leer este README en español, abrí [README.es.md](README.es.md).
