# Organizador de Archivos por Categorías

Este proyecto es un **organizador de archivos automático** escrito en Python.  
La idea es simple: le decís qué carpeta querés ordenar, y el programa clasifica los archivos en subcarpetas según su extensión (imágenes, documentos, videos, etc.).
---

## 🚀 Funcionalidades

- Clasifica archivos en las categorías:
  - **Imagenes**: jpg, jpeg, png, gif, webp
  - **Documentos**: pdf, doc, docx, xls, xlsx, txt
  - **Videos**: mp4, mkv, avi, mov
  - **Audio**: mp3, wav, flac
  - **Comprimidos**: zip, rar, 7z
  - **Otros**: todo lo que no entre en las categorías anteriores
- **Modo simulación (`--dry-run`)**: muestra lo que haría sin mover nada.
- Crea automáticamente las carpetas de destino si no existen.
- Maneja **archivos duplicados** agregando un número (ej: `archivo (1).pdf`).
- Resumen al final con la cantidad de archivos por categoría.

---

## 📦 Requisitos

- Python 3.x instalado en tu sistema.
- No necesita librerías externas: solo usa módulos estándar (`os`, `shutil`, `argparse`).

---

## ⚙️ Uso

3. Cloná el repositorio:
   ```bash
   git clone https://github.com/Nahuel1819/organizador-archivos.git
   cd organizador-archivos

2. ejemplo de uso de simulacion: 
python main.py --input ruta/a/la/carpeta --dry-run

3. ejemplo de uso real:
python main.py --input ruta/a/la/carpeta

---
## 🌍 English
For the English version of this README, check [README.md](README.md).
