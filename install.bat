@echo off
setlocal
cd /d "%~dp0"
python -c "import sys,tkinter;assert sys.version_info[:2]==(3,11) and sys.maxsize>2**32" >nul 2>nul
if errorlevel 1 goto launcher
python -m venv .venv || goto fail
goto deps
:launcher
py -3.11 -m venv .venv
if not errorlevel 1 goto deps
if exist "%LocalAppData%\Programs\Python\Python311\python.exe" goto localpython
echo Python 3.11 is missing. Windows Package Manager can install it for your user.
choice /C YN /M "Install Python 3.11"
if errorlevel 2 goto fail
winget install --id Python.Python.3.11 --exact --scope user --architecture x64 || goto fail
:localpython
"%LocalAppData%\Programs\Python\Python311\python.exe" -m venv .venv || goto fail
:deps
".venv\Scripts\python.exe" -m pip install --no-cache-dir -r requirements-win.lock || goto fail
".venv\Scripts\python.exe" -m pip check || goto fail
".venv\Scripts\python.exe" -c "import tkinter,sounddevice,webrtcvad,win32crypt,desktop;print('Microphones:',sum(d['max_input_channels']>0 for d in sounddevice.query_devices()))" || goto fail
".venv\Scripts\python.exe" -m unittest test_online test_relay test_studio || goto fail
".venv\Scripts\python.exe" shortcuts.py || goto fail
echo SETUP COMPLETE. Open ZENO Relay from your desktop or Start menu.
pause
exit /b 0
:fail
echo Setup stopped. Check the message above. Requires Python 3.11 x64 with Tk.
pause
exit /b 1
