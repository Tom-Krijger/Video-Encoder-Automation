# Video Encoder Automation

A lightweight Python utility designed to batch-process and transcode video files using FFmpeg. This script automatically scans an input directory, applies predefined encoding settings, and saves the optimized files to an output directory.

## Features
* **Batch Processing:** Automatically loops through all .mp4 files in the input folder.
* **Custom Transcoding:** Uses FFmpeg (libx264) to encode video files with a target video bitrate (25000k) and a fixed framerate (25 fps).
* **Directory Management:** Automatically creates the output directory if it doesn't already exist.

## Prerequisites
* Python 3.x installed on your system.
* * FFmpeg installed locally, specifically placed in `C:\Tools\ffmpeg\` so that the executable is located at `C:\Tools\ffmpeg\bin\ffmpeg.exe`.

### Important Note for Windows Users
Ensure that your `batch.bat` file is located in the same directory as `video.py`. If you choose to move the files, make sure the path references inside both the script and the batch file are updated to point to the correct locations.

## Project Structure
```text
├── encoder.py
├── input/       # Place your source .mp4 files here
└── output/      # Transcoded files will be saved here

## How to Use
1. Place the .mp4 files you want to process into the input directory.
2. Ensure your FFmpeg path matches the location configured in `ffmpeg_path` inside the script.
3. Run the script:
   - Using the batch file (Windows): Double-click `batch.bat`
   - Using the command line: `python encoder.py`
4. Find your processed videos in the output directory.
