# PySort

A safe, rule-based file organizer built with Python.

## Features
- Organize files by category: Images, Videos, Audio, Documents, Archives, Code, and Others.
- Preview changes with `--dry-run` (default).
- Move files with `--apply`.
- Avoid overwriting files by generating a unique destination name.
- Ignore folders and files beginning with a dot.

## Requirements
- Python 3.10+

## Usage
```bash
python pysort.py "C:/Users/YourName/Downloads"
```

Preview only (default):
```bash
python pysort.py "C:/Users/YourName/Downloads" --dry-run
```

Actually move files:
```bash
python pysort.py "C:/Users/YourName/Downloads" --apply
```

## Safety
PySort only scans the selected folder's immediate files. It does not delete files. Review the preview before using `--apply`.

## License
MIT
