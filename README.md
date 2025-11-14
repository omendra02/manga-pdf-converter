# Manga CBZ to PDF Converter

A Python tool designed for manga readers to convert CBZ (Comic Book ZIP) files to PDF format. Perfect for converting your downloaded manga collections from CBZ format into readable PDFs.

## Workflow: CBZ → Images → PDF

1. **Download your manga in CBZ format** - CBZ files are essentially ZIP archives containing manga page images
2. **Extract images** - The tool automatically extracts all images (PNG, JPG, etc.) from the CBZ file
3. **Sort and merge** - Images are sorted in the correct page sequence and merged into a single PDF
4. **Generate PDF** - One PDF is created per CBZ file with a recognizable filename

## Features

- ✅ Extracts images from CBZ (ZIP) files automatically
- ✅ Natural sorting - handles page numbers correctly (page10 comes after page2, not before)
- ✅ Preserves image quality when converting to PDF
- ✅ Smart naming - extracts volume/chapter info from CBZ filenames
- ✅ Batch processing - convert entire manga collections at once
- ✅ Supports all common image formats (PNG, JPG, JPEG, GIF, BMP, WEBP)

## Installation

1. **Install Python 3.7 or higher** (check with `python3 --version`)

2. **Install dependencies:**

```bash
python3 -m pip install -r requirements.txt
```

## Usage

### Convert a Single Manga Volume

```bash
python3 cbz_to_pdf.py "Jujutsu Kaisen v00 (2021) (Digital) (1r0n) (f2).cbz"
```

This will create a PDF in the same directory as the CBZ file.

### Convert with Custom Output Directory

```bash
python3 cbz_to_pdf.py "Jujutsu Kaisen v00.cbz" ./pdfs
```

### Batch Convert Entire Manga Collection

Convert all CBZ files in a directory (perfect for converting a full manga series):

```bash
python3 batch_convert.py "/path/to/your/manga/folder"
```

**Example:**
```bash
python3 batch_convert.py "/Users/facets/Downloads/Jujutsu Kaisen Vol. 00-30+Epi. (1r0n+TCB+innit)"
```

This will:
- Find all CBZ files in the directory (and subdirectories)
- Convert each one to PDF
- Save all PDFs in a `pdfs` folder within the source directory

### Specify Custom Output for Batch Conversion

```bash
python3 batch_convert.py "/path/to/manga/folder" "/path/to/output/folder"
```

## How It Works

### Step-by-Step Process

1. **CBZ Extraction**: The CBZ file (which is a ZIP archive) is extracted to a temporary directory
2. **Image Discovery**: All image files are found (PNG, JPG, JPEG, GIF, BMP, WEBP)
3. **Natural Sorting**: Images are sorted using natural order (handles numbered pages correctly)
   - ✅ Correct: `page1.png, page2.png, page10.png, page11.png`
   - ❌ Wrong: `page1.png, page10.png, page11.png, page2.png`
4. **Format Conversion**: Images are converted to RGB format (required for PDF compatibility)
5. **PDF Generation**: All images are merged into a single PDF file
6. **Naming**: PDF filename is generated from the CBZ filename, extracting volume/chapter information

### Example Conversion

**Input CBZ File:**
```
Jujutsu Kaisen v00 (2021) (Digital) (1r0n) (f2).cbz
```

**Process:**
- Extracts ~195 images from the CBZ
- Sorts them in correct page order
- Merges into one PDF

**Output PDF:**
```
Jujutsu Kaisen v00 (v00).pdf
```

## Output Structure

When using batch conversion, the tool creates a `pdfs` folder in your source directory:

```
Your Manga Folder/
├── Jujutsu Kaisen v00.cbz
├── Jujutsu Kaisen v01.cbz
├── Jujutsu Kaisen v02.cbz
└── pdfs/
    ├── Jujutsu Kaisen v00 (v00).pdf
    ├── Jujutsu Kaisen v01 (v01).pdf
    └── Jujutsu Kaisen v02 (v02).pdf
```

## Use Cases

### Perfect For:

- 📚 Converting downloaded manga collections from CBZ to PDF
- 📱 Reading manga on devices that prefer PDF format
- 🗂️ Organizing manga libraries in PDF format
- 📦 Batch processing entire manga series
- 💾 Archiving manga in a single-file format per volume

### Typical Workflow:

1. Download manga volumes in CBZ format
2. Place all CBZ files in a folder
3. Run batch conversion: `python3 batch_convert.py "/path/to/folder"`
4. Find all PDFs in the `pdfs` subfolder
5. Enjoy reading your manga in PDF format!

## Requirements

- **Python 3.7+**
- **Pillow (PIL) >= 10.0.0** (automatically installed via requirements.txt)

## Troubleshooting

### "No images found in CBZ file"
- The CBZ file might be corrupted or empty
- Try extracting it manually to verify contents

### "Permission denied"
- Make sure you have write permissions in the output directory
- Try using a different output location

### Large file sizes
- PDFs maintain image quality, so they can be large
- Each volume typically results in a 90-120MB PDF file

## License

MIT
