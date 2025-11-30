@echo off
cd /d E:\VsCode_\mini\fake_job_detector
start powershell -NoExit -Command "python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000"
timeout /t 3
python -m streamlit run src/ui/app.py
