@echo off
setlocal enabledelayedexpansion

cd /d "D:\STUDY\currency"

echo.
echo ========================================
echo Currency Converter - Setup & Run
echo ========================================
echo.

REM Try to compile and run Java version first
echo [1] Attempting to compile Java version...
javac -encoding UTF-8 -d . .\*.java 2>nul
if !errorlevel! equ 0 (
    echo [2] Java compilation successful! Launching GUI...
    echo.
    java -cp . currencyConverter.CurrencyConverter
    if !errorlevel! equ 0 (
        goto end
    )
)

echo.
echo Java version failed or unavailable.
echo.
echo [3] Running Python version (command-line interface)...
echo.

if exist "converter_python.py" (
    python "converter_python.py"
    if !errorlevel! equ 0 (
        goto end
    )
    echo Error: Python version failed
    echo Please ensure Python is installed on your system.
) else (
    echo Error: converter_python.py not found
)

:end
echo.
echo ========================================
echo Application finished.
echo ========================================
pause
endlocal
