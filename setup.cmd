@echo off
cd /d "%~dp0"
python -m venv .venv || goto fail
.venv\Scripts\python -m pip install -r requirements.txt || goto fail
.venv\Scripts\python studio.py demo || goto fail
start "" "outputs\demo.mp4"
exit /b 0
:fail
echo Check Python 3.11+ and internet connection.
pause
exit /b 1
