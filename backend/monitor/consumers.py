from channels.generic.websocket import AsyncWebsocketConsumer
import json
import base64
import cv2
import numpy as np
from .ai_engine import analyze


class StudentConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()

    async def receive(self, text_data):
        data = json.loads(text_data)

        # Decode image frame
        image_data = base64.b64decode(data["frame"])
        np_arr = np.frombuffer(image_data, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        # AI Analysis
        result = analyze(frame)

        # Send to all teachers
        await self.channel_layer.group_send(
            "teachers",
            {
                "type": "send_status",
                "message": result
            }
        )

    async def disconnect(self, close_code):
        pass


class TeacherConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add("teachers", self.channel_name)
        await self.accept()

    async def send_status(self, event):
        await self.send(text_data=json.dumps(event["message"]))
