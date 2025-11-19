import cv2
from typing import Tuple


class Piano:
    def __init__(self, image: cv2.typing.MatLike, piano_location: Tuple[int, int, int, int]):
        self.image = image
        self.piano_location = piano_location

class PianoReader:
    def __init__(self, video: cv2.VideoCapture, piano: Piano):
        self.video = video
        self.piano = piano