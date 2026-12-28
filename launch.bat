@echo off
cd /d "%~dp0"
title QuizCraft - keep this window open
if not exist run.py goto notunzipped
if exist python\python.exe goto portable
py -3 -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>nul
if not errorlevel 1 goto launcher
python -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>nul
if not errorlevel 1 goto installed
echo Python was not found. It will be downloaded once into this folder.
echo Internet is needed this first time only. Nothing is installed on your laptop.
powershell -NoProfile -ExecutionPolicy Bypass -File tools\get_python.ps1
if errorlevel 1 goto end
if not exist python\python.exe goto end
:portable
python\python.exe run.py %*
goto end
:launcher
py -3 run.py %*
goto end
:installed
python run.py %*
goto end
:notunzipped
echo Please unzip the whole folder first: right-click the zip file and choose "Extract All".
:end
pause
