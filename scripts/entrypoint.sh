#!/bin/bash

PID=$(pgrep -f "streamlit run src/app.py")
if [ -n "$PID" ]; then
    kill $PID
fi

nohup .venv/bin/streamlit run src/app.py > app.log 2>&1 &

echo "Application started with PID: $!"
