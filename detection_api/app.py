from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import Response
import numpy as np
import cv2
from ultralytics import YOLO

app = FastAPI()

model = YOLO("yolov8n.pt")


@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    contents = await file.read()

    np_arr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    if img is None:
        raise HTTPException(status_code=400, detail="Uploaded file is not a readable image.")

    results = model(img)

    for result in results:
        boxes = result.boxes.xyxy.cpu().numpy()
        for box in boxes:
            x1, y1, x2, y2 = map(int, box)
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)

    encoded, buffer = cv2.imencode(".jpg", img)
    if not encoded:
        raise HTTPException(status_code=500, detail="Could not encode detection image.")

    return Response(content=buffer.tobytes(), media_type="image/jpeg")
