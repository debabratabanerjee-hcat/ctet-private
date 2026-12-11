# CTET Paper II – Revision Kit (Social Science)

Combination: CDP + Hindi (Language I) + English (Language II) + Social Science

| File | What it is |
|---|---|
| `CTET_Paper2_Revision_Kit.pdf` | **The main PDF**: last-day checklist, exam strategy, cheat sheets and a 100-question practice paper with answers |
| `cheatsheets.md` | Cheat sheets (source) |
| `CTET_Paper2_SST_Practice.md` | Practice paper with answers (source) |
| `CTET_Revision_Kit.html` | HTML version (open in a browser) |
| `build.py` | Script that builds the HTML/PDF |

## Rebuild the PDF
```bash
pip install markdown
python build.py
google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=CTET_Paper2_Revision_Kit.pdf CTET_Revision_Kit.html
```
The Hindi text needs the **Noto Sans Devanagari** font installed.

> Note: no one knows the actual exam questions in advance. The questions are based on frequently tested CTET concepts.
