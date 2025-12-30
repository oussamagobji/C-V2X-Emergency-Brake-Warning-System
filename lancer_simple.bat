@echo off
REM Script pour lancer la simulation simple C-V2X Emergency Brake Warning System avec installation automatique de matplotlib si besoin
cd /d %~dp0
where python >nul 2>nul
if %errorlevel%==0 (
    python -m pip show matplotlib >nul 2>nul
    if %errorlevel% neq 0 (
        echo Installation de matplotlib...
        python -m pip install matplotlib
    )
    python simple_cv2x_demo.py
    pause
    exit /b 0
)
where py >nul 2>nul
if %errorlevel%==0 (
    py -m pip show matplotlib >nul 2>nul
    if %errorlevel% neq 0 (
        echo Installation de matplotlib...
        py -m pip install matplotlib
    )
    py simple_cv2x_demo.py
    pause
    exit /b 0
)
if exist "%~dp0python.exe" (
    "%~dp0python.exe" -m pip show matplotlib >nul 2>nul
    if %errorlevel% neq 0 (
        echo Installation de matplotlib...
        "%~dp0python.exe" -m pip install matplotlib
    )
    "%~dp0python.exe" simple_cv2x_demo.py
    pause
    exit /b 0
)
echo Python n'est pas dans le PATH et n'a pas ete trouve localement. Veuillez l'installer ou ajouter python.exe au PATH.
pause
