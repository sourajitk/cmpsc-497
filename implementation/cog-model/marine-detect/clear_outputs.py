#!/usr/bin/env python
"""
clear_outputs.py - Script to safely clear Marine-Detect output folders while preserving reports
"""

import os
import shutil
import sys
from pathlib import Path

def clear_output_folder(base_path="output", preserve_reports=True):
    """Clear contents of the output folder while preserving report directories"""
    
    # Convert to absolute path for safety
    output_dir = Path(base_path).absolute()
    
    # Safety check: Make sure the path contains 'output' to avoid accidental deletion
    if not ('output' in str(output_dir).lower()):
        print(f"ERROR: '{output_dir}' does not appear to be an output directory.")
        print("For safety, this script only works on directories containing 'output' in the path.")
        return False
        
    print(f"Preparing to clear: {output_dir}")
    
    # Check if the directory exists
    if not output_dir.exists():
        print(f"Directory doesn't exist yet. Creating {output_dir}")
        output_dir.mkdir(parents=True, exist_ok=True)
        return True
    
    # List of items to be preserved (collected before asking for confirmation)
    preserved_items = []
    items_to_delete = []
    
    # Identify what to delete and what to preserve
    for item in output_dir.iterdir():
        # Check if this is a reports directory (either named "reports" or contains "reports" in path)
        if preserve_reports and ('reports' in str(item).lower() or item.name.lower().endswith('_reports')):
            preserved_items.append(item)
        else:
            items_to_delete.append(item)
    
    # If nothing to delete, inform user and return
    if not items_to_delete:
        print(f"No items to delete in {output_dir} (excluding preserved report directories).")
        return True
    
    # Ask for confirmation before deleting
    print(f"Found {len(items_to_delete)} items to delete and {len(preserved_items)} report directories to preserve.")
    confirm = input(f"Are you sure you want to delete these items in {output_dir}? (y/n): ")
    if confirm.lower() != 'y':
        print("Operation cancelled.")
        return False
    
    try:
        # Delete all selected items
        for item in items_to_delete:
            if item.is_file():
                item.unlink()
                print(f"Deleted file: {item}")
            elif item.is_dir():
                shutil.rmtree(item)
                print(f"Deleted directory: {item}")
        
        # Report on preserved items
        for item in preserved_items:
            print(f"Preserved: {item}")
        
        print(f"Successfully cleared {output_dir} (while preserving report directories)")
        return True
    
    except Exception as e:
        print(f"Error clearing output directory: {e}")
        return False

if __name__ == "__main__":
    # Allow specifying a different output path as command line argument
    output_path = sys.argv[1] if len(sys.argv) > 1 else "output"
    
    # Check if we should preserve reports (default is True)
    preserve_reports = True
    if len(sys.argv) > 2 and sys.argv[2].lower() == "delete-all":
        preserve_reports = False
        print("WARNING: Will delete ALL contents including report directories!")
    
    # Clear the output folder
    if clear_output_folder(output_path, preserve_reports):
        print("Output folder clearing completed successfully.")
        
        # Create standard subdirectories if needed
        Path(output_path, "fishinv_results").mkdir(exist_ok=True)
        if preserve_reports:
            Path(output_path, "fishinv_reports").mkdir(exist_ok=True)
            Path(output_path, "megafauna_reports").mkdir(exist_ok=True)
        Path(output_path, "megafauna_results").mkdir(exist_ok=True)
        
        print("Created standard output subdirectories.")
    else:
        print("Failed to clear output folder.")