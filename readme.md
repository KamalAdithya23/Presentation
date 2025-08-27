# Auto PPT Generator

Turn any block of text, markdown, or prose into a **styled PowerPoint presentation** by reusing an uploaded template.

##  Features
- Paste or upload bulk text (Markdown / prose).
- Enter optional guidance (e.g. "Make this an investor pitch deck").
- Provide your own **LLM API key** (not stored).
- Upload a **PowerPoint template** (`.pptx` / `.potx`).
- Auto-generate a `.pptx` file with template styles (fonts, colors, images).

## Tech Stack
- **Frontend**: Streamlit (UI for text input, template upload, download).
- **Backend**: FastAPI (handles LLM + PPT generation).
- **Slide Generation**: `python-pptx`.

##  Repo Structure
