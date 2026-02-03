#!/usr/bin/env python3
"""
File Renamer - Batch rename files with patterns.
"""

import os
import re
import argparse
import json
from typing import List, Dict
from pathlib import Path


def list_files(directory: str, pattern: str = "*") -> List[Path]:
    """List files in directory matching pattern."""
    path = Path(directory)
    return list(path.glob(pattern))


def rename_files(files: List[Path], find: str, replace: str, 
                use_regex: bool = False, counter: bool = False,
                start: int = 1, padding: int = 3) -> List[Dict]:
    """Rename files matching pattern."""
    results = []
    count = start
    
    for filepath in files:
        if not filepath.is_file():
            continue
            
        new_name = filepath.name
        
        if use_regex:
            new_name = re.sub(find, replace, filepath.stem) + filepath.suffix
        else:
            new_name = filepath.name.replace(find, replace)
        
        if counter:
            counter_str = f"_{str(count).zfill(padding)}"
            new_name = f"{filepath.stem}{counter_str}{filepath.suffix}"
            count += 1
        
        if new_name != filepath.name:
            new_path = filepath.parent / new_name
            os.rename(filepath, new_path)
            results.append({'old': str(filepath), 'new': str(new_path)})
        else:
            results.append({'old': str(filepath), 'new': 'unchanged'})
    
    return results


def add_prefix(files: List[Path], prefix: str) -> List[Dict]:
    """Add prefix to filenames."""
    return rename_files(files, "^", prefix)


def add_suffix(files: List[Path], suffix: str) -> List[Dict]:
    """Add suffix to filenames (before extension)."""
    results = []
    for filepath in files:
        if filepath.is_file():
            new_name = f"{filepath.stem}{suffix}{filepath.suffix}"
            new_path = filepath.parent / new_name
            os.rename(filepath, new_path)
            results.append({'old': str(filepath), 'new': str(new_path)})
    return results


def change_extension(files: List[Path], new_ext: str) -> List[Dict]:
    """Change file extension."""
    if not new_ext.startswith('.'):
        new_ext = '.' + new_ext
    results = []
    for filepath in files:
        if filepath.is_file():
            new_name = f"{filepath.stem}{new_ext}"
            new_path = filepath.parent / new_name
            os.rename(filepath, new_path)
            results.append({'old': str(filepath), 'new': str(new_path)})
    return results


def lowercase(files: List[Path]) -> List[Dict]:
    """Convert filenames to lowercase."""
    results = []
    for filepath in files:
        new_name = filepath.name.lower()
        new_path = filepath.parent / new_name
        if filepath != new_path:
            os.rename(filepath, new_path)
            results.append({'old': str(filepath), 'new': str(new_path)})
    return results


def numeric_sort(files: List[Path]) -> List[Path]:
    """Sort files numerically by name."""
    def sort_key(f):
        nums = re.findall(r'\d+', f.name)
        return int(nums[0]) if nums else 0
    return sorted(files, key=sort_key)


def preview_changes(files: List[Path], find: str, replace: str,
                   use_regex: bool = False, counter: bool = False) -> List[Dict]:
    """Preview what files would be renamed."""
    results = []
    count = 1
    
    for filepath in files:
        if not filepath.is_file():
            continue
        
        original = filepath.name
        new_name = filepath.stem
        
        if use_regex:
            new_name = re.sub(find, replace, new_name)
        else:
            new_name = new_name.replace(find, replace)
        
        if counter:
            new_name = f"{new_name}_{str(count).zfill(3)}"
            count += 1
        
        new_name = f"{new_name}{filepath.suffix}"
        
        results.append({
            'original': original,
            'new': new_name,
            'changed': original != new_name
        })
    
    return results


def main():
    parser = argparse.ArgumentParser(
        description="Batch rename files"
    )
    parser.add_argument('directory', nargs='?', default='.', help='Directory to process')
    parser.add_argument('-p', '--pattern', default='*', help='File pattern (e.g., "*.txt")')
    parser.add_argument('-f', '--find', help='Text to find')
    parser.add_argument('-r', '--replace', help='Text to replace with')
    parser.add_argument('--regex', action='store_true', use regex patterns')
    parser.add_argument('--prefix', help='Add prefix to all files')
    parser.add_argument('--suffix', help='Add suffix to all files')
    parser.add_argument('--ext', help='Change extension')
    parser.add_argument('--lowercase', action='store_true', help='Convert to lowercase')
    parser.add_argument('--counter', action='store_true', help='Add numeric counter')
    parser.add_argument('--start', type=int, default=1, help='Counter start value')
    parser.add_argument('--padding', type=int, default=3, help='Counter padding (001)')
    parser.add_argument('--preview', action='store_true', help='Preview changes only')
    parser.add_argument('--json', action='store_true', help='JSON output')
    
    args = parser.parse_args()
    
    directory = Path(args.directory)
    if not directory.exists():
        print(f"Error: Directory {directory} not found")
        return
    
    files = list_files(str(directory), args.pattern)
    
    if args.preview:
        if args.find:
            results = preview_changes(files, args.find, args.replace or '', args.regex, args.counter)
        else:
            results = [{'file': f.name, 'note': 'No changes specified'}]
    elif args.lowercase:
        results = lowercase(files)
    elif args.prefix:
        results = add_prefix(files, args.prefix)
    elif args.suffix:
        results = add_suffix(files, args.suffix)
    elif args.ext:
        results = change_extension(files, args.ext)
    elif args.find:
        results = rename_files(files, args.find, args.replace or '', args.regex, args.counter, args.start, args.padding)
    else:
        # Just list files
        results = [{'file': f.name} for f in files]
    
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            if r.get('changed') == False:
                print(f"  {r['original']}")
            elif 'old' in r and r['old'] != r.get('new'):
                print(f"  {r['old']} -> {r['new']}")
            elif 'file' in r:
                print(f"  {r['file']}")
            else:
                print(f"  {r.get('new', r.get('old', 'unknown'))}")


if __name__ == "__main__":
    main()
