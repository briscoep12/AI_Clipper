import ffmpeg
import os
import subprocess



# Executable Path
ffmpeg_binary = r"C:\Users\ender\Downloads\ffmpeg-8.1.1-essentials_build\ffmpeg-8.1.1-essentials_build\bin\ffmpeg.exe"

# Target Paths
VideoFile = r"C:\Users\ender\OneDrive\Pictures\WIN_20250730_17_15_27_Pro - Trim.mp4"
OutputFile = r"C:\Users\ender\OneDrive\Desktop\Python Projects\AI_clipping_agent\.vscode\VIdeos\outputTEST1.mp4"

StartTime = "00:00:05" 
Duration = "00:00:05"  # 5 seconds duration (from 05 to 10)

# Optimized FFmpeg Call
subprocess.run([
    ffmpeg_binary, 
    "-y",               # Overwrite existing files
    "-i", VideoFile,    # Input file
    "-ss", StartTime,   # Fast seek BEFORE input (resets timebase to 0)
    "-t", Duration,     # Use duration instead of -to for safer seeking
    "-avoid_negative_ts", "make_zero",
    "-c:v", "libx264",  # Re-encode video
    "-c:a", "aac",      # Re-encode audio
    "-async", "1",
    OutputFile
])