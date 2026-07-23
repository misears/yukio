@echo off
setlocal EnableExtensions

echo === Yukio Installer Script (Setup Data Folders) ===

REM Check Python (requires Python 3.10+)
set "PYTHON_CMD="
set "PY_MAJOR="
set "PY_MINOR="

for /f "tokens=1,2" %%A in ('python -c "import sys; print(sys.version_info[0], sys.version_info[1])" 2^>nul') do (
    set "PY_MAJOR=%%A"
    set "PY_MINOR=%%B"
    set "PYTHON_CMD=python"
)

if not defined PYTHON_CMD (
    for /f "tokens=1,2" %%A in ('py -3 -c "import sys; print(sys.version_info[0], sys.version_info[1])" 2^>nul') do (
        set "PY_MAJOR=%%A"
        set "PY_MINOR=%%B"
        set "PYTHON_CMD=py -3"
    )
)

if not defined PYTHON_CMD (
    echo Python 3.10+ not found. Please install Python 3.10 or newer from https://www.python.org/downloads/windows/
    pause
    exit /b 1
)

if %PY_MAJOR% LSS 3 (
    echo Detected Python %PY_MAJOR%.%PY_MINOR%. Yukio requires Python 3.10 or newer.
    pause
    exit /b 1
)

if %PY_MAJOR% EQU 3 if %PY_MINOR% LSS 10 (
    echo Detected Python %PY_MAJOR%.%PY_MINOR%. Yukio requires Python 3.10 or newer.
    pause
    exit /b 1
)

echo Using Python %PY_MAJOR%.%PY_MINOR% via %PYTHON_CMD%

set YUKIO=%APPDATA%\Yukio

echo Creating directories...
mkdir "%YUKIO%\memory" "%YUKIO%\state" "%YUKIO%\plans" "%YUKIO%\logs" "%YUKIO%\rollback" "%YUKIO%\tts\piper" "%YUKIO%\tts\voices" "%YUKIO%\config" 2>nul

echo Initializing memory...
if not exist "%YUKIO%\memory\yukio_memory.json" (
    > "%YUKIO%\memory\yukio_memory.json" echo {
    >>"%YUKIO%\memory\yukio_memory.json" echo   "version": 1,
    >>"%YUKIO%\memory\yukio_memory.json" echo   "preferences": {
    >>"%YUKIO%\memory\yukio_memory.json" echo     "default_permission_preset": "Studio",
    >>"%YUKIO%\memory\yukio_memory.json" echo     "tts_engine": "piper"
    >>"%YUKIO%\memory\yukio_memory.json" echo   },
    >>"%YUKIO%\memory\yukio_memory.json" echo   "facts": {"companion_name": "Yukio"},
    >>"%YUKIO%\memory\yukio_memory.json" echo   "projects": {},
    >>"%YUKIO%\memory\yukio_memory.json" echo   "emotional_baseline": {},
    >>"%YUKIO%\memory\yukio_memory.json" echo   "audit": []
    >>"%YUKIO%\memory\yukio_memory.json" echo }
)

echo Initializing state...
> "%YUKIO%\state\session_state.json" echo {"presence":"IDLE","active_plan":null}
> "%YUKIO%\state\last_known_good.json" echo {"timestamp":null,"plans":{}}
type nul > "%YUKIO%\state\action_journal.jsonl"

echo Done.
echo Now copy piper.exe into: %YUKIO%\tts\piper\
echo And copy your Piper voice files (.onnx and .json) into: %YUKIO%\tts\voices\
pause
