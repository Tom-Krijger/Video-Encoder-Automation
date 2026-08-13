import os
import subprocess

FFMPEG_PATH = r"C:\Tools\ffmpeg\bin\ffmpeg.exe"
INPUT_DIR = "input"
OUTPUT_DIR = "output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

if os.path.exists(INPUT_DIR):
    for filename in os.listdir(INPUT_DIR):
        if filename.endswith(".mp4"):
            input_file = os.path.join(INPUT_DIR, filename)
            output_file = os.path.join(OUTPUT_DIR, filename)
            
            command = [
                FFMPEG_PATH,
                "-i", input_file,
                "-c:v", "libx264",
                "-b:v", "25000k",
                "-r", "25",
                "-y",
                output_file
            ]
            
            print(f"Processing: {filename}...")
            subprocess.run(command)
            
    print("Done.")
else:
    print(f"Error: Directory '{INPUT_DIR}' not found.")