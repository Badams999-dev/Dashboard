import os
import re
import requests
import subprocess
from pathlib import Path

WIKI_HOME = Path('wiki_repo/Home.md')
DOCS_DIR = Path('docs')
HTML_DIR = Path('html')
IMG_DIR = Path('images')

DOCS_DIR.mkdir(exist_ok=True)
HTML_DIR.mkdir(exist_ok=True)
IMG_DIR.mkdir(exist_ok=True)

# Parse links from Home.md
markdown = WIKI_HOME.read_text()
links = re.findall(r'\[(.*?)\]\((https://[^\s]+)\)', markdown)

for text, url in links:
    filename = url.split('/')[-1]
    # determine category based on first word (letters/numbers) in filename
    m = re.match(r'([A-Za-z0-9]+)', filename)
    category = m.group(1) if m else 'misc'
    cat_docs = DOCS_DIR / category
    cat_html = HTML_DIR / category
    cat_img = IMG_DIR / category
    cat_docs.mkdir(exist_ok=True)
    cat_html.mkdir(exist_ok=True)
    cat_img.mkdir(exist_ok=True)
    doc_path = cat_docs / filename
    html_filename = Path(filename).stem + '.html'
    html_path = cat_html / html_filename
    if not doc_path.exists():
        print(f'Downloading {filename}...')
        r = requests.get(url)
        r.raise_for_status()
        doc_path.write_bytes(r.content)
    ext = doc_path.suffix.lower()
    if ext == '.docx':
        subprocess.run(['pandoc', str(doc_path), '-o', str(html_path), '--extract-media', str(cat_img)], check=True)
    elif ext == '.pdf':
        tmp_prefix = html_path.with_suffix('')
        subprocess.run(['pdftohtml', '-c', '-noframes', str(doc_path), str(tmp_prefix)], check=True)
        for f in cat_html.glob(Path(filename).stem + '*.png'):
            (cat_img / f.name).write_bytes(f.read_bytes())
            f.unlink()
    else:
        print(f'Skipping unsupported file: {filename}')
print('Done.')
