import lmstudio as lms
import cv2
import moviepy
from pydantic import BaseModel
from smolagents import OpenAIServerModel, ToolCallingAgent
from langchain.agents import create_agent
from deepagents import create_deep_agent
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate



#Everything below might get deleted
#Reply Parsing and cleaning
class ClipReply(BaseModel):
    FileName: str
    ClipSummary: str
    Timestamp: str
parser = PydanticOutputParser(pydantic_object=ClipReply)

#Agent Format
prompt = ChatPromptTemplate.from_messages([
#("History","{chat_history}"),
("human","{query}"),
("placeholder", "{agent_scratchpad}"),
]).partial(format_instructions = parser.get_format_instructions())

#Agent Structure
Clipper = create_deep_agent(
   model= lms.llm("google/gemma-4-e4b"),
   
   #tools=[ClippingTool],
   system_prompt= """
    You are a video editor tasked with looking over videos and 
    finding clips for engaging short form content. 
    Parse video files and edit clips using the python tool and add user 
    input for extra parameters if requested.
    Wrap the output in this format and provide no other text\n{format_instructions}
""",
)
#Calling the Agent
#UserFile = str(input("Paste file path here"))
UserInput = print(str(input("How do you want it clipped?")))
#Clipper.invoke({"messages": [{"role": "user", "file":"{UserFile}", "content":"{UserInput}"}]})

Clipper.invoke({"messages": [{"role": "user", "content":"{UserInput}"}]})




def clipper(UserInput):
    #Grabbing the clip
    clip = cv2.VideoCapture(UserInput)
    FrameWidth = int(clip.get(3))
    FrameHeight = int(clip.get(4))
    fps = clip.get(cv2.CAP_PROP_FPS)

    #Initializing video reader
    fourcc = cv2.VideoWriter.fourcc(*'mp4v')
    output = cv2.VideoWriter('newclip.mp4', fourcc, fps, (FrameWidth, FrameHeight))

    #Reading the video
    while clip.isOpened():
        ret, frame = clip.read()
        if not ret:
            break
        else:
            output.write(frame)
            #shows frames live
            #cv2.imshow('Frame', frame)


    #releasing resources
    clip.release()
    output.release()
    return 'newclip.mp4'
           
