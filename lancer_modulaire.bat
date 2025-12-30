@echo off
REM Script pour lancer la simulation modulaire C-V2X Emergency Brake Warning System
cd /d %~dp0
where python >nul 2>nul
if %errorlevel%==0 (
    python modular_cv2x_demo.py
    pause
    exit /b 0
)
where py >nul 2>nul
if %errorlevel%==0 (
    py modular_cv2x_demo.py
    pause
    exit /b 0
)
if exist "%~dp0python.exe" (
    "%~dp0python.exe" modular_cv2x_demo.py
    pause
    exit /b 0
)
echo Python n'est pas dans le PATH et n'a pas ete trouve localement. Veuillez l'installer ou ajouter python.exe au PATH.
pause
