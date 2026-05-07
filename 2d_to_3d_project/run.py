import uvicorn
import os

if __name__ == "__main__":
    # Create required folders if they don't exist
    os.makedirs("static/uploads", exist_ok=True)
    os.makedirs("static/outputs", exist_ok=True)
    
    print("--- Starting 2D to 3D Server ---")
    # Note: we use "main:app" now because main.py is in the root
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)