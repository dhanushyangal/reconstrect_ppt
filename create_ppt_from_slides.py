#!/usr/bin/env python3
"""
Standalone script to create PPTX from HTML slides in the slides/ directory
Usage: python create_ppt_from_slides.py [output_name]
"""

import sys
import os
from pathlib import Path
import re

# Add parent directory to path to import utils
sys.path.insert(0, str(Path(__file__).parent))

from utils.screenshot import capture_slide_screenshots
from utils.export import create_pptx_from_screenshots


def sanitize_filename(filename: str) -> str:
    """Remove invalid characters from filename for Windows compatibility"""
    # Remove invalid Windows filename characters: < > : " / \ | ? *
    sanitized = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Replace spaces with underscores
    sanitized = sanitized.replace(' ', '_')
    # Remove multiple consecutive underscores
    sanitized = re.sub(r'_+', '_', sanitized)
    return sanitized.strip('_')


def find_slide_files(slides_dir: str = "slides") -> list:
    """
    Find all HTML slide files in the slides directory, sorted by number
    
    Args:
        slides_dir: Directory containing HTML slides
        
    Returns:
        List of slide file paths, sorted by slide number
    """
    slides_path = Path(slides_dir)
    
    if not slides_path.exists():
        print(f"ERROR: Slides directory '{slides_dir}' not found!")
        return []
    
    # Find all HTML files matching slide_N.html pattern
    slide_files = []
    for html_file in sorted(slides_path.glob("slide_*.html")):
        slide_files.append(str(html_file))
    
    if not slide_files:
        print(f"ERROR: No slide files found in '{slides_dir}' directory!")
        print(f"   Looking for files matching: slide_*.html")
        return []
    
    print(f"Found {len(slide_files)} slide files")
    return slide_files


def create_ppt_from_slides(output_name: str = None, slides_dir: str = "slides"):
    """
    Create a PPTX file from HTML slides
    
    Args:
        output_name: Name for the output PPTX file (without extension)
                    If None, uses "presentation"
        slides_dir: Directory containing HTML slides
    """
    print("="*70)
    print("Creating PPTX from HTML Slides")
    print("="*70)
    
    # Find slide files
    slide_files = find_slide_files(slides_dir)
    
    if not slide_files:
        return False
    
    # Determine output filename
    if output_name is None:
        output_name = "presentation"
    
    # Sanitize output filename
    safe_output_name = sanitize_filename(output_name)
    output_file = f"exports/{safe_output_name}.pptx"
    
    print(f"\nStep 1: Capturing screenshots from HTML slides...")
    print(f"   Slides directory: {slides_dir}")
    print(f"   Found {len(slide_files)} slides")
    
    # Capture screenshots
    screenshots = capture_slide_screenshots(slide_files, output_dir="screenshots")
    
    if not screenshots:
        print("ERROR: Failed to capture screenshots!")
        return False
    
    print(f"\nStep 2: Creating PPTX file...")
    print(f"   Output file: {output_file}")
    
    # Create PPTX
    try:
        pptx_file = create_pptx_from_screenshots(
            screenshots,
            output_file=output_file,
            presentation_title=output_name
        )
        
        print("\n" + "="*70)
        print("SUCCESS! PPTX file created successfully!")
        print("="*70)
        print(f"\nFile location: {Path(pptx_file).absolute()}")
        print(f"Total slides: {len(screenshots)}")
        print(f"\nYou can now open this file in PowerPoint, Keynote, or Google Slides!")
        
        return True
        
    except Exception as e:
        print(f"\nERROR creating PPTX: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    # Get output name from command line argument if provided
    output_name = None
    if len(sys.argv) > 1:
        output_name = sys.argv[1]
    
    # Run the conversion
    success = create_ppt_from_slides(output_name)
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)
