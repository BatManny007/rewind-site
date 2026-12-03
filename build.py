"""Builds site/privacy.html from store/PRIVACY.md (tiny Markdown subset: headings, lists, bold, code, links)."""
import html, re, pathlib
root = pathlib.Path(__file__).resolve().parent
md = (root.parent / 'store' / 'PRIVACY.md').read_text()

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    s = re.sub(r'\[(.+?)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', s)
    return s

out, in_list = [], False
for line in md.splitlines():
    if line.startswith('- '):
        if not in_list: out.append('<ul>'); in_list = True
        out.append(f'<li>{inline(line[2:])}</li>'); continue
    if in_list: out.append('</ul>'); in_list = False
    if line.startswith('# '): out.append(f'<h1>{inline(line[2:])}</h1>')
    elif line.startswith('## '): out.append(f'<h2>{inline(line[3:])}</h2>')
    elif line.strip(): out.append(f'<p>{inline(line)}</p>')
if in_list: out.append('</ul>')
body = '\n'.join(out)
page = (root / 'template.html').read_text().replace('{{TITLE}}', 'Rewind privacy policy').replace('{{BODY}}', body)
(root / 'privacy.html').write_text(page)
print('privacy.html written')
