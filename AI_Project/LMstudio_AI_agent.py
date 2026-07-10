from smolagents import OpenAIServerModel, ToolCallingAgent, logger #Agent calling
import ffmpeg #Clipping
import os #File Handling
import subprocess # Clipping for ffmpeg
from PyQt5.QtWidgets import QFileDialog #File Handling
import logging

# Executable Path
ffmpeg_binary = r"C:\Users\ender\Downloads\ffmpeg-8.1.1-essentials_build\ffmpeg-8.1.1-essentials_build\bin\ffmpeg.exe"

def clipper(FileInput):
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
    
#New Agent code

#Model config
Model =OpenAIServerModel(
    model_id="Local-model",
    api_base="http://localhost:1234/v1",
    api_key="Blank",
)

#Create Agent
Agent =ToolCallingAgent(
    name="Clippy",
    model = Model,
    tools =[],
)

#Video Parsing
def select_video(FileInput):
    try:
        FileInput.video_path= QFileDialog.getOpenFileName(FileInput)
        if FileInput.video_path:
    except Exception as e:
        logger.error(f"Video not found:{e}")
        return 

ConversationContext =[]
#Output
while True:
    FileInput=str(input("Copy and paste video file path. "))
    UserInput = str(input("Any additonal conditions? If none, hit 'enter' "))

    #Adds Context for future use
    ConversationContext.append(f"User:{UserInput}")

    if UserInput == None:
        response = Agent.run(FileInput)
    else:
        response = Agent.run(UserInput)
        response = Agent.run(FileInput)







