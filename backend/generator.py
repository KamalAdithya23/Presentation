from pptx import Presentation

def generate_ppt(text, guidance, api_key, output_path):
    # Always start with a new blank presentation
    prs = Presentation()

    # Split text into chunks (paragraphs become slides)
    slides_text = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

    for i, chunk in enumerate(slides_text):
        layout = prs.slide_layouts[1] if len(prs.slide_layouts) > 1 else prs.slide_layouts[0]
        slide = prs.slides.add_slide(layout)

        # Title
        if slide.shapes.title:
            slide.shapes.title.text = guidance or f"Slide {i+1}"

        # Content (safe fallback)
        if len(slide.placeholders) > 1:
            slide.placeholders[1].text = chunk # type: ignore
        else:
            # fallback: add a textbox manually
            left, top, width, height = 1000000, 2000000, 8000000, 4000000
            textbox = slide.shapes.add_textbox(left, top, width, height) # type: ignore
            textbox.text = chunk

    prs.save(output_path)
