from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
from .processor import generate_3d_result

app = FastAPI()

# Enable CORS so the HTML file can talk to the Backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create folders
os.makedirs("static/uploads", exist_ok=True)
os.makedirs("static/outputs", exist_ok=True)

# Mount the static folder so we can see the images in the browser
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    return FileResponse('index.html')

@app.post("/convert")
async def convert_image(file: UploadFile = File(...)):
    input_path = f"static/uploads/{file.filename}"
    output_path = f"static/outputs/3d_{file.filename}"

    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Process
    generate_3d_result(input_path, output_path)

    return {
        "status": "Success",
        "input_image": f"/{input_path}",
        "output_3d_image": f"/{output_path}"
    }