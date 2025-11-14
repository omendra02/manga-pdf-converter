#!/usr/bin/env python3
"""
Batch CBZ to PDF Converter
Processes multiple CBZ files or directories containing CBZ files.
"""

import os
import sys
from pathlib import Path
from cbz_to_pdf import convert_cbz_to_pdf


def find_cbz_files(path: str) -> list:
    """
    Find all CBZ files in a directory (recursively).
    
    Args:
        path: Directory path or file path
        
    Returns:
        List of CBZ file paths
    """
    cbz_files = []
    path_obj = Path(path)
    
    if path_obj.is_file():
        if path_obj.suffix.lower() == '.cbz':
            cbz_files.append(str(path_obj))
    elif path_obj.is_dir():
        cbz_files.extend([
            str(p) for p in path_obj.rglob('*.cbz')
        ])
        cbz_files.extend([
            str(p) for p in path_obj.rglob('*.CBZ')
        ])
    else:
        raise ValueError(f"Path does not exist: {path}")
    
    return sorted(cbz_files)


def batch_convert(input_path: str, output_dir: str = None):
    """
    Convert all CBZ files found in the input path.
    
    Args:
        input_path: File, directory, or list of files to process
        output_dir: Output directory for PDFs (default: creates 'pdfs' folder)
    """
    cbz_files = find_cbz_files(input_path)
    
    if not cbz_files:
        print(f"No CBZ files found in: {input_path}")
        return
    
    print(f"Found {len(cbz_files)} CBZ file(s) to convert\n")
    
    # Set up output directory
    if output_dir is None:
        if os.path.isdir(input_path):
            output_dir = os.path.join(input_path, 'pdfs')
        else:
            output_dir = os.path.join(os.path.dirname(input_path), 'pdfs')
    
    os.makedirs(output_dir, exist_ok=True)
    print(f"Output directory: {output_dir}\n")
    
    # Convert each CBZ file
    successful = 0
    failed = 0
    
    for i, cbz_path in enumerate(cbz_files, 1):
        cbz_name = os.path.basename(cbz_path)
        print(f"[{i}/{len(cbz_files)}] Processing: {cbz_name}")
        
        try:
            pdf_path = convert_cbz_to_pdf(cbz_path, output_dir)
            print(f"  ✓ Success: {os.path.basename(pdf_path)}\n")
            successful += 1
        except Exception as e:
            print(f"  ✗ Failed: {e}\n")
            failed += 1
    
    # Summary
    print("=" * 60)
    print(f"Conversion complete!")
    print(f"  Successful: {successful}")
    print(f"  Failed: {failed}")
    print(f"  Output directory: {output_dir}")


def main():
    """Main entry point for command-line usage."""
    if len(sys.argv) < 2:
        print("Usage: python batch_convert.py <input_path> [output_directory]")
        print("\nExamples:")
        print("  python batch_convert.py 'Jujutsu Kaisen Vol. 00-30+Epi.'")
        print("  python batch_convert.py 'file.cbz'")
        print("  python batch_convert.py './cbz_files' './pdf_output'")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        batch_convert(input_path, output_dir)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

