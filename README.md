# File Renamer

Batch rename files with patterns and rules.

## Features

- Find and replace text
- Regular expression support
- Add prefixes/suffixes
- Change extensions
- Convert to lowercase
- Add numeric counters
- Preview changes before applying
- Zero dependencies

## Usage

### Preview changes
```bash
python file_renamer.py --preview -f "old" -r "new"
```

### Rename files
```bash
# Find and replace
python file_renamer.py -f "IMG" -r "Photo"

# Regular expressions
python file_renamer.py -f "IMG_\d+" -r "Photo" --regex

# Add prefix
python file_renamer.py --prefix "vacation_"

# Add suffix
python file_renamer.py --suffix "_backup"

# Change extension
python file_renamer.py --ext ".png"

# Convert to lowercase
python file_renamer.py --lowercase

# Add numeric counter
python file_renamer.py --counter --start 1 --padding 3
# IMG_001, IMG_002, etc.
```

## Options

| Option | Description |
|--------|-------------|
| `-p, --pattern` | File pattern (default: *) |
| `--regex` | Use regular expressions |
| `--preview` | Show what would happen |
| `--start` | Counter start value |
| `--padding` | Zero padding (001 vs 1) |

## Use Cases

- Photo collections
- Document organization
- Music libraries
- Project file cleanup
- Batch processing

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
