FROM python:3.9-slim

ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    git \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

RUN git clone https://github.com/ultralytics/ultralytics.git \
    && cd ultralytics \
    && pip install --no-cache-dir . \
    && cd .. \
    && rm -rf ultralytics \
    && pip uninstall -y opencv-python \
    && pip install --no-cache-dir --force-reinstall opencv-python-headless

RUN python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"

COPY detection_api ./detection_api

COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["./entrypoint.sh"]
