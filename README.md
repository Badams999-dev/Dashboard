# Document Organizer

This repo includes a script to download the documents listed in the project wiki and convert them to HTML. Images are extracted into a dedicated folder.

## Requirements
- Python 3
- `requests` Python package
- `pandoc` and `poppler-utils` (`pdftohtml`)

On Ubuntu these can be installed with:
```bash
apt-get update && apt-get install -y pandoc poppler-utils python3-pip
pip install requests
```

## Usage
Clone the wiki and run the script:
```bash
git clone https://github.com/Badams999-dev/Dashboard.wiki.git wiki_repo
python3 scripts/wiki_organizer.py
```
Generated HTML files appear in the `html/` folder and images in `images/`.
