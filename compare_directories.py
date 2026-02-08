#!/usr/bin/env python3
"""
Directory Comparison Tool
Compares files in Old_Data and TSV_Data directories (ignoring extensions)
Finds overlapping files and identifies missing files
"""

import os
from pathlib import Path

def get_all_files_without_extension(directory):
    """Get all filenames in directory and subdirectories, without extensions"""
    files = set()
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            # Skip system files like .DS_Store
            if filename.startswith('.'):
                continue
            # Remove extension and add to set
            name_without_ext = Path(filename).stem
            files.add(name_without_ext)
    return files

def main():
    old_data_dir = "/Users/raleigh/Desktop/FIG/Custom_LLM_Materials/Old_Data"
    tsv_data_dir = "/Users/raleigh/Desktop/FIG/Custom_LLM_Materials/TSV_Data"
    
    print("=" * 80)
    print("DIRECTORY COMPARISON TOOL")
    print("=" * 80)
    
    # Get all files from both directories (without extensions)
    print("Scanning Old_Data directory...")
    old_files = get_all_files_without_extension(old_data_dir)
    print(f"Found {len(old_files)} unique filenames (excluding system files)")
    
    print("Scanning TSV_Data directory...")
    tsv_files = get_all_files_without_extension(tsv_data_dir)
    print(f"Found {len(tsv_files)} unique filenames (excluding system files)")
    
    # Find overlapping files
    overlapping_files = old_files.intersection(tsv_files)
    missing_files = old_files - tsv_files
    extra_files = tsv_files - old_files
    
    print("\n" + "=" * 50)
    print("ANALYSIS RESULTS")
    print("=" * 50)
    
    print(f"📊 Files in Old_Data: {len(old_files)}")
    print(f"📊 Files in TSV_Data: {len(tsv_files)}")
    print(f"✅ Overlapping files: {len(overlapping_files)}")
    print(f"❌ Missing from TSV_Data: {len(missing_files)}")
    print(f"➕ Extra in TSV_Data: {len(extra_files)}")
    
    print("\n" + "=" * 50)
    print("OVERLAPPING FILES")
    print("=" * 50)
    
    overlapping_sorted = sorted(list(overlapping_files))
    for i, filename in enumerate(overlapping_sorted, 1):
        print(f"{i:3d}. {filename}")
    
    if missing_files:
        print("\n" + "=" * 50)
        print("MISSING FILES (in Old_Data but NOT in TSV_Data)")
        print("=" * 50)
        
        missing_sorted = sorted(list(missing_files))
        for i, filename in enumerate(missing_sorted, 1):
            print(f"{i:3d}. {filename}")
    
    if extra_files:
        print("\n" + "=" * 50)
        print("EXTRA FILES (in TSV_Data but NOT in Old_Data)")
        print("=" * 50)
        
        extra_sorted = sorted(list(extra_files))
        for i, filename in enumerate(extra_sorted, 1):
            print(f"{i:3d}. {filename}")
    
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    if len(missing_files) == 0:
        print("✅ All files from Old_Data have been successfully converted to TSV_Data!")
    else:
        print(f"⚠️  {len(missing_files)} files are missing from TSV_Data and need to be processed.")

if __name__ == "__main__":
    main()