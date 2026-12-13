# Android Downloads Organizer

A lightweight Python CLI utility built in Termux/Ubuntu to automatically sort messy Android `Downloads` folders into categorized subfolders.

## Features
- **Category Sorting:** Sorts files into `Images`, `Documents`, `Audio_Video`, `Archives`, and `Installers`.
- **Dry-Run Mode (`--dry-run`):** Preview where files will go before moving anything.
- **Date Subfolders (`--by-date`):** Optional `YYYY-MM` organization inside each category.

## Usage
```bash
python3 organize.py --dry-run
python3 organize.py --by-date
```
