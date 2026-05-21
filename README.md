# YOLO Detection API (Docker)

A lightweight FastAPI service that runs YOLOv8 object detection and
returns the uploaded image with bounding boxes drawn around detected objects.

## Quick start

### Prerequisites

- Docker installed (version 20.10+ recommended)
- Optional: Python 3 for running the example client locally

### Build the Docker image

Run from the project root (where `Dockerfile` and `requirements.txt` are):

```bash
docker build -t yolo-api .
```

### Run the container

Start the API and map port 8000:

```bash
docker run --name yolo-api -p 8000:8000 yolo-api
```

The API will be available at:

```
http://localhost:8000
```

## Use the API

1) With `curl` (uploads `test.jpg`, saves response to `output.jpg`):

```bash
curl -X POST http://localhost:8000/detect \
  -F "file=@test.jpg" \
  --output output.jpg
```

2) With the Python example client:

```bash
python client.py
```

Edit the `url` inside `client.py` if the API is hosted elsewhere.

## Development mode (no rebuild)

Mount the API folder so code changes are reflected without rebuilding:

```bash
docker run --rm --name yolo-dev -p 8000:8000 \
  -v "$PWD/detection_api:/app/detection_api" \
  yolo-api
```

## Key files

- `Dockerfile` — image build and model/requirements install
- `requirements.txt` — Python dependencies
- `entrypoint.sh` — starts Uvicorn inside the container
- `detection_api/app.py` — FastAPI application and `/detect` endpoint
- `client.py` — example client that POSTs an image and saves the annotated result

## Notes & troubleshooting

- Model: uses YOLOv8n (a lightweight YOLOv8 variant). This reduces resource
  usage but trade-offs apply for accuracy.
- OpenCV: `opencv-python-headless` is used to avoid GUI dependencies in Docker.
- If the container doesn't start, inspect logs with:

```bash
docker logs yolo-api
```

- If builds are slow or fail due to network issues, re-run the build; model
  weights may be downloaded during the image build.
- If you need GPU acceleration, you'll need a GPU-enabled base image and
  appropriate drivers (this project is configured for CPU-only use).

