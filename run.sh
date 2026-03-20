#!/bin/bash
cd "$HOME"
python3 -m streamlit run "/Users/mila/Desktop/3:20 클로드 교육 B반/apps/todo-designer/app.py" \
  --server.port=8501 \
  --server.address=0.0.0.0 \
  --server.headless=true \
  --browser.gatherUsageStats=false
