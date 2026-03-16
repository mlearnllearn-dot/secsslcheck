#!/usr/bin/env bash

# Start the FastAPI app with Uvicorn.
# Defaults to port 8000, but honors the PORT env var if set.

PORT="${PORT:-8000}"
uvicorn main:app --host 0.0.0.0 --port "$PORT" --reload
