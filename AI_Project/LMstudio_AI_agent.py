from smolagents import OpenAIServerModel, ToolCallingAgent, logger, tool #Agent calling
import ffmpeg #Clipping
import os #File Handling
import subprocess # Clipping for ffmpeg
from PyQt5.QtWidgets import QFileDialog #File Handling
import cv2
import numpy as np
from typing import List, Tuple, Dict, Optional
from Video_handling_For_Ai_lmstudio import VideoInputProcessor
from ClippingTool import clipper
#Tools
@tool
def load_video(path):
    processor = VideoInputProcessor()
    if not processor.load_video(path):
        raise ValueError(f"Cannot open video: {path}")
    return processor.get_total_frames()

@tool
def clip_video(FileInput, StartTime, EndTime):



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
    tools =[load_video],
)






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