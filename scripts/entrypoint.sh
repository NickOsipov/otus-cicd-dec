#!/bin/bash

export PYTHONPATH=.

PID=$(pgrep -f "streamlit run src/app.py")
if [ -n "$PID" ]; then
    kill $PID
    echo "Application stopped with PID: $PID"
fi

echo "Starting application..."

nohup .venv/bin/streamlit run src/app.py > app.log 2>&1 &

PID=$!

if [ -n "$PID" ]; then
    echo "Application started with PID: $PID"
else
    echo "Application failed to start"
fi
