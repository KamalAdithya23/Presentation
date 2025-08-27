from fastapi import FastAPI, Form, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
from generator import generate_ppt
import tempfile
import os
import traceback

app = FastAPI(title="Auto PPT Generator API")

@app.post("/generate")
async def generate_presentation(
    background_tasks: BackgroundTasks,
    text: str = Form(...),
    guidance: str = Form(""),
    api_key: str = Form(...)
):
    # Create a temporary output file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pptx") as tmp:
        output_path = tmp.name

    try:
        generate_ppt(text, guidance, api_key, output_path)

        # Schedule deletion AFTER response is sent
        background_tasks.add_task(os.remove, output_path)

        return FileResponse(
            output_path,
            filename="generated_presentation.pptx",
            media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation"
        )
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"PPT generation failed: {str(e)}")
