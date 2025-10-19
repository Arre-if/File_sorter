# File Organizer

## Description
A simple Python script to automatically organize files in a specified folder by file type. The script moves files into subfolders based on their extensions, such as PDFs, Word documents, images, presentations, etc.

## How it works
1. Scans the specified folder (`source_folder`).
2. Checks the extension of each file.
3. Creates a subfolder for each file type if it doesn't exist.
4. Moves the file into the corresponding folder.

## Supported file types
- PDF: `.pdf`
- Word: `.docx`, `.txt`
- Images: `.jpg`, `.jpeg`, `.png`, `.gif`
- Presentations: `.pptx`

## Example folder structure after running the script

Learning/
│
├─ PDFs/
│ └─ example.pdf
├─ WORD/
│ └─ document.docx
├─ IMAGES/
│ └─ photo.jpg
└─ PRESENTATIONS/
└─ slides.pptx

## How to use
1. Download the script `file_organizer.py`.
2. Set the path to your folder in the `source_folder` variable.
3. Run the script:
```bash
python file_organizer.py