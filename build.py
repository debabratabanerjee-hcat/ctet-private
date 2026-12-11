import markdown, re
a = open('cheatsheets.md', encoding='utf-8').read()
b = open('CTET_Paper2_SST_Practice.md', encoding='utf-8').read()
b = b.split('---', 1)[1]  # drop title/intro
b = b.split('## Highest-Weightage')[0]
b = re.sub(r'^## ', '### ', b, flags=re.M)
b = re.sub(r'^### (History|Geography|Polity|SST Pedagogy)', r'#### \1', b, flags=re.M)
b = re.sub(r'^\d+\. ', lambda m: '**Q' + m.group(0).strip().rstrip('.') + '.** ', b, flags=re.M)
src = (a + '\n' + b).replace('- [ ]', '- ☐')
out, prev = [], ''
for line in src.split('\n'):
    kind = lambda l: 'list' if l.startswith('- ') else 'table' if l.startswith('|') else 'blank' if not l.strip() else 'text'
    if kind(line) in ('list','table') and kind(prev) not in (kind(line),'blank'): out.append('')
    if kind(line)=='text' and kind(prev)=='table': out.append('')
    if kind(line)=='text' and line.startswith('**Q') and prev.strip(): out.append('')
    out.append(line); prev = line
html = markdown.markdown('\n'.join(out), extensions=['tables','md_in_html'])
css = """
@page{size:A4;margin:14mm 13mm}
body{font-family:'Noto Sans','Noto Sans Devanagari',sans-serif;font-size:10.5pt;line-height:1.45;color:#1a1a1a}
h1{color:#fff;background:#0b3d91;padding:14px;border-radius:6px;text-align:center;margin:0}
h1+h3{text-align:center;color:#0b3d91}
h2{color:#0b3d91;border-bottom:3px solid #f39c12;padding-bottom:3px;page-break-before:always;margin-top:0}
h3{color:#c0392b;margin:12px 0 4px;page-break-after:avoid}
h4{color:#16a085;margin:10px 0 4px}
table{border-collapse:collapse;width:100%;margin:6px 0;page-break-inside:avoid;font-size:9.8pt}
th{background:#0b3d91;color:#fff}th,td{border:1px solid #aab;padding:4px 6px;text-align:left;vertical-align:top}
tr:nth-child(even) td{background:#f2f5fb}
.box{background:#fff7e6;border-left:5px solid #f39c12;padding:9px 12px;margin:10px 0;border-radius:4px}
ul{margin:4px 0;padding-left:20px}li{margin:2px 0}
p{margin:4px 0}hr{display:none}blockquote{background:#fdecea;border-left:5px solid #c0392b;margin:6px 0;padding:6px 10px}
strong{color:#0b2a66}
"""
html = html.replace('<h2>1. One Day', '<h2 style="page-break-before:avoid;margin-top:14px">1. One Day')
open('CTET_Revision_Kit.html','w',encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{html}</body></html>')
