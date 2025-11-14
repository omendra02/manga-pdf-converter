#!/usr/bin/env python3
"""
CBZ to PDF Converter
Extracts images from CBZ (zip) files and converts them to PDFs.
"""

import os
import sys
import zipfile
import tempfile
import shutil
from pathlib import Path
from typing import List, Optional
from PIL import Image
import re


def natural_sort_key(text: str) -> tuple:
    """
    Generate a key for natural sorting (handles numbers correctly).
    Example: "page10.png" comes after "page2.png"
    """
    def convert(text_part):
        return int(text_part) if text_part.isdigit() else text_part.lower()
    
    return tuple(convert(c) for c in re.split(r'(\d+)', text))


def extract_cbz(cbz_path: str, extract_to: str) -> List[str]:
    """
    Extract CBZ file and return list of image file paths.
    
    Args:
        cbz_path: Path to the CBZ file
        extract_to: Directory to extract files to
        
    Returns:
        List of image file paths sorted naturally
    """
    image_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'}
    image_files = []
    
    with zipfile.ZipFile(cbz_path, 'r') as zip_ref:
        # Extract all files
        zip_ref.extractall(extract_to)
        
        # Find all image files
        for root, dirs, files in os.walk(extract_to):
            for file in files:
                file_path = os.path.join(root, file)
                if Path(file).suffix.lower() in image_extensions:
                    image_files.append(file_path)
    
    # Sort images naturally (handles page numbers correctly)
    image_files.sort(key=lambda x: natural_sort_key(os.path.basename(x)))
    
    return image_files


def images_to_pdf(image_paths: List[str], output_pdf_path: str):
    """
    Convert a list of images to a single PDF.
    
    Args:
        image_paths: List of paths to image files
        output_pdf_path: Path where the PDF will be saved
    """
    if not image_paths:
        raise ValueError("No images found to convert to PDF")
    
    images = []
    for img_path in image_paths:
        try:
            img = Image.open(img_path)
            # Convert to RGB if necessary (PDF doesn't support RGBA)
            if img.mode == 'RGBA':
                # Create white background
                rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                rgb_img.paste(img, mask=img.split()[3] if img.mode == 'RGBA' else None)
                images.append(rgb_img)
            elif img.mode != 'RGB':
                images.append(img.convert('RGB'))
            else:
                images.append(img)
        except Exception as e:
            print(f"Warning: Could not open image {img_path}: {e}")
            continue
    
    if not images:
        raise ValueError("No valid images found to convert to PDF")
    
    # Save as PDF
    if len(images) == 1:
        images[0].save(output_pdf_path, 'PDF', resolution=100.0)
    else:
        images[0].save(
            output_pdf_path,
            'PDF',
            resolution=100.0,
            save_all=True,
            append_images=images[1:]
        )


def generate_pdf_name(cbz_filename: str) -> str:
    """
    Generate a recognizable PDF name from CBZ filename.
    Based on the example: "Jujutsu Kaisen - c001 (v00) - p001 [VIZ Media] [Digital] [1r0n].pdf"
    
    Args:
        cbz_filename: Name of the CBZ file (without extension)
        
    Returns:
        PDF filename with .pdf extension
    """
    # Remove .cbz extension if present
    name = cbz_filename.replace('.cbz', '').replace('.CBZ', '')
    
    # Try to extract volume/chapter info from common patterns
    # Pattern: "Series v##" or "Series Vol. ##" or "Series c###"
    volume_match = re.search(r'[vV](?:ol\.?\s*)?(\d+)', name)
    chapter_match = re.search(r'[cC](\d+)', name)
    
    # Clean up the name - remove common patterns and keep the series name
    # Remove common suffixes like (Digital), (1r0n), etc.
    clean_name = re.sub(r'\([^)]*\)', '', name)
    clean_name = re.sub(r'\[[^\]]*\]', '', clean_name)
    clean_name = clean_name.strip()
    
    # Build PDF name
    pdf_name = clean_name
    
    # Add volume info if found
    if volume_match:
        vol_num = volume_match.group(1).zfill(2)
        pdf_name = f"{pdf_name} (v{vol_num})"
    
    # Add chapter info if found
    if chapter_match:
        ch_num = chapter_match.group(1).zfill(3)
        pdf_name = f"{pdf_name} - c{ch_num}"
    
    # Clean up extra spaces and add .pdf
    pdf_name = re.sub(r'\s+', ' ', pdf_name).strip()
    pdf_name = f"{pdf_name}.pdf"
    
    return pdf_name


def convert_cbz_to_pdf(cbz_path: str, output_dir: Optional[str] = None) -> str:
    """
    Convert a CBZ file to PDF.
    
    Args:
        cbz_path: Path to the CBZ file
        output_dir: Directory to save the PDF (default: same directory as CBZ)
        
    Returns:
        Path to the created PDF file
    """
    cbz_path = os.path.abspath(cbz_path)
    
    if not os.path.exists(cbz_path):
        raise FileNotFoundError(f"CBZ file not found: {cbz_path}")
    
    if not cbz_path.lower().endswith('.cbz'):
        raise ValueError(f"File is not a CBZ file: {cbz_path}")
    
    # Determine output directory
    if output_dir is None:
        output_dir = os.path.dirname(cbz_path)
    else:
        output_dir = os.path.abspath(output_dir)
        os.makedirs(output_dir, exist_ok=True)
    
    # Generate PDF filename
    cbz_filename = os.path.basename(cbz_path)
    pdf_filename = generate_pdf_name(cbz_filename)
    output_pdf_path = os.path.join(output_dir, pdf_filename)
    
    # Create temporary directory for extraction
    with tempfile.TemporaryDirectory() as temp_dir:
        print(f"Extracting {cbz_filename}...")
        image_paths = extract_cbz(cbz_path, temp_dir)
        
        if not image_paths:
            raise ValueError(f"No images found in CBZ file: {cbz_path}")
        
        print(f"Found {len(image_paths)} images")
        print(f"Converting to PDF: {pdf_filename}...")
        
        images_to_pdf(image_paths, output_pdf_path)
        
        print(f"PDF created successfully: {output_pdf_path}")
    
    return output_pdf_path


def main():
    """Main entry point for command-line usage."""
    if len(sys.argv) < 2:
        print("Usage: python cbz_to_pdf.py <cbz_file> [output_directory]")
        print("\nExample:")
        print("  python cbz_to_pdf.py 'Jujutsu Kaisen v00.cbz'")
        print("  python cbz_to_pdf.py 'Jujutsu Kaisen v00.cbz' ./output")
        sys.exit(1)
    
    cbz_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        pdf_path = convert_cbz_to_pdf(cbz_path, output_dir)
        print(f"\n✓ Success! PDF saved to: {pdf_path}")
    except Exception as e:
        print(f"\n✗ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

