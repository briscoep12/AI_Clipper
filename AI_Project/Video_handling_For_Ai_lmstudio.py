import cv2
import numpy as np
from typing import List, Tuple, Optional
from smolagents import OpenAIServerModel, ToolCallingAgent, logger #Agent calling

class VideoInputProcessor:
    """Handles video file inputs for AI models."""
    
    def __init__(self):
        self.cap = None
    
    def load_video(self, path: str) -> bool:
        """Load a video file. Returns True on success."""
        try:
            self.cap = cv2.VideoCapture(path)
            if not self.cap.isOpened():
                return False
            fps = self.cap.get(cv2.CAP_PROP_FPS)
            total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
            print(f"Loaded video: {total_frames} frames at {fps:.1f} FPS")
            return True
        except Exception as e:
            print(f"Error loading video: {e}")
            return False
    
    def get_frame(self, index: int) -> Optional[np.ndarray]:
        """Extract a frame by absolute index."""
        if not self.cap or not self.cap.isOpened():
            return None
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, index)
        ret, frame = self.cap.read()
        if ret:
            return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # Convert to RGB for AI models
        return None
    
    def get_next_frame(self) -> Optional[np.ndarray]:
        """Get the next available frame."""
        if not self.cap or not self.cap.isOpened():
            return None
        ret, frame = self.cap.read()
        if ret:
            return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return None
    
    def get_frames(self, start_index: int, count: int) -> List[np.ndarray]:
        """Extract a range of frames."""
        frames = []
        for i in range(start_index, min(start_index + count, self.get_total_frames() + 1)):
            frame = self.get_frame(i)
            if frame is not None:
                frames.append(frame)
        return frames
    
    def get_total_frames(self) -> int:
        """Return total frame count."""
        if not self.cap or not self.cap.isOpened():
            return 0
        return int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    def close(self):
        """Release video resources."""
        if self.cap is not None:
            self.cap.release()
    
 #   def transcribe_Audio(self):
        model = whisper.load_model("base")
        Transcript = model.transcribe(f'{self}')
        return Transcript["text"]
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

def VideoParser(frames):
    processor = VideoInputProcessor()
    total = processor.get_total_frames()
    if total == 0:
        return []
    return processor.get_frames(0,total)



#if __name__ == "__main__":
    processor = VideoInputProcessor()
    if processor.load_video("input.mp4"):
        # Extract first 5 frames for model input
        sample_frames = processor.get_frames(0, 5)
        print(f"Extracted {len(sample_frames)} frames")
        processor.close()
