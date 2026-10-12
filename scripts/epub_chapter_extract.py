#!/usr/bin/env python3
"""Extract a book EPUB's documents to markdown, in spine order.

Usage: python3 epub_chapter_extract.py <book.epub> <outdir>

Writes <outdir>/text/<stem>.md for every content document in the OPF spine and
prints the mapping. Chapters are usually c01..cNN; appendices (acronym lists,
glossaries) are often single giant <table> documents -- if the generic renderer
would silently drop those, a table-only fallback recovers them; the spine listing marks any
file whose output is STILL undersized vs its source (figure-only or empty doc). Never trust the corpus without a size-check: output md bytes
should be in a sane ratio to the source xhtml bytes.

Requires bs4 (with lxml present for best parsing; falls back to html.parser).
"""
import sys, zipfile, re
from pathlib import Path
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup

NS = {'o': 'http://www.idpf.org/2007/opf'}


def _table_md(t):
    rows = []
    for tr in t.find_all('tr'):
        cells = [c.get_text(' ', strip=True).replace('\n', ' ').replace('|', '/')
                 for c in tr.find_all(['td', 'th'])]
        while cells and cells[-1] == '':
            cells.pop()
        if cells:
            rows.append('| ' + ' | '.join(cells) + ' |')
    if not rows:
        return ''
    sep = '|' + ' --- |' * (max(r.count('|') for r in rows) - 1)
    return '\n'.join([rows[0], sep] + rows[1:])


def render_node(el, out):
    name = el.name
    if name in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
        lvl = int(name[1])
        t = el.get_text(' ', strip=True)
        if t:
            out.append('\n' + '#' * lvl + ' ' + t + '\n')
    elif name == 'p':
        t = el.get_text(' ', strip=True)
        if t:
            out.append(t + '\n')
    elif name == 'table':
        rows = el.find_all('tr')
        if rows:
            mdrows = []
            for tr in rows:
                cells = [c.get_text(' ', strip=True).replace('\n', ' ').replace('|', '/')
                         for c in tr.find_all(['td', 'th'], recursive=False)]
                if cells:
                    mdrows.append('| ' + ' | '.join(cells) + ' |')
            if mdrows:
                out.append(mdrows[0])
                out.append('|' + ' --- |' * (mdrows[0].count('|') - 1))
                out.extend(mdrows[1:])
                out.append('')
    elif name == 'li':
        t = el.get_text(' ', strip=True)
        if t and not el.find('li'):
            marker = '1.' if el.find_parent('ol') is not None else '-'
            out.append(marker + ' ' + t)
    elif name == 'figcaption':
        t = el.get_text(' ', strip=True)
        if t:
            out.append('*' + t + '*\n')
    elif name in ('div', 'section', 'article', 'blockquote', 'span', 'aside', 'figure', 'main'):
        for c in el.find_all(recursive=False):
            render_node(c, out)


def xhtml_to_md(xhtml: str) -> str:
    try:
        soup = BeautifulSoup(xhtml, 'lxml')
    except Exception:
        soup = BeautifulSoup(xhtml, 'html.parser')
    body = soup.body or soup
    out = []
    for el in body.find_all(recursive=False):
        render_node(el, out)
    md = re.sub(r'\n{3,}', '\n\n', '\n'.join(out))
    # Undersized-output fallback: appendix-style docs are sometimes ONE huge
    # <table> that the generic renderer yields almost nothing for. Re-extract
    # table-only, re-prepending the intro <p> (usage notes) if present. Do not
    # treat the first row as a header: acronym tables often start with data.
    if len(md.strip()) < max(400, 0.05 * len(xhtml)):
        big = [t for t in soup.find_all('table') if len(t.find_all('tr')) >= 5]
        if big:
            parts = []
            first_p = body.find('p')
            if first_p:
                note = ' '.join(first_p.get_text(' ', strip=True).split())
                if note:
                    parts.append(note)
            parts += [_table_md(t) for t in big]
            md = re.sub(r'\n{3,}', '\n\n', '\n\n'.join(parts))
    return md


def main(epub_path, outdir):
    epub = Path(epub_path)
    outdir = Path(outdir)
    textdir = outdir / 'text'
    textdir.mkdir(parents=True, exist_ok=True)
    z = zipfile.ZipFile(epub)
    opf_path = None
    for n in z.namelist():
        if n.endswith('.opf'):
            opf_path = n
            break
    if not opf_path:
        sys.exit('no .opf found')
    root = ET.fromstring(z.read(opf_path))
    hrefs = {}
    for it in root.find('o:manifest', NS):
        if it.get('media-type', '').endswith('xhtml') or (it.get('href') or '').endswith('.xhtml'):
            hrefs[it.get('id')] = it.get('href')
    spine = [hrefs[i.get('idref')] for i in root.find('o:spine', NS) if i.get('idref') in hrefs]
    base = opf_path.rsplit('/', 1)[0] if '/' in opf_path else ''
    for href in spine:
        src = (base + '/' + href) if base else href
        raw = z.read(src).decode('utf-8', 'replace')
        md = xhtml_to_md(raw)
        stem = Path(href).stem
        (textdir / f'{stem}.md').write_text(md, encoding='utf-8')
        ratio_note = ''
        if len(md.strip()) < max(400, 0.05 * len(raw)):
            ratio_note = '\tWARNING: undersized vs source (figure-only or empty doc?)'
        print(f'{stem}.md\t{len(md)} chars\t{src}{ratio_note}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
