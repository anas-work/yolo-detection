#!/bin/bash

echo "Starting Detection API..."

uvicorn detection_api.app:app --host 0.0.0.0 --port 8000