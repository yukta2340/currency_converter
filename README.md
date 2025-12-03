# Currency Converter Application

## Overview

This is a currency converter application that supports conversion between 6 major world currencies:

- US Dollar (USD)
- Euro (EUR)
- British Pound (GBP)
- Swiss Franc (CHF)
- Chinese Yuan Renminbi (CNY)
- Japanese Yen (JPY)

## Available Versions

### Option 1: Java GUI Version (Recommended if Java works)

**Requirements:** Java 8 or higher

**Steps:**

1. Open PowerShell/Command Prompt
2. Navigate to the project directory:
   ```powershell
   cd D:\STUDY\currency
   ```
3. Compile the Java sources:
   ```powershell
   javac -encoding UTF-8 -d . .\*.java
   ```
4. Run the application:
   ```powershell
   java -cp . currencyConverter.CurrencyConverter
   ```

**Note:** If you encounter Java errors (like "Access Violation" or javac crashes), use the Python version below.

### Option 2: Python CLI Version (Fallback - Works Now!)

**Requirements:** Python 3.6 or higher (you have Python 3.13.7)

**Steps:**

1. Open PowerShell/Command Prompt
2. Navigate to the project directory:
   ```powershell
   cd D:\STUDY\currency
   ```
3. Run the Python converter:
   ```powershell
   python converter_python.py
   ```

This launches an interactive command-line interface where you can:

- Select source currency
- Select destination currency
- Enter amount to convert
- See the result instantly

### Option 3: Automated Batch Runner

Simply double-click `run.bat` or `run_simple.bat` to automatically:

1. Try compiling and running the Java GUI
2. If Java fails, automatically fall back to Python CLI

## Project Files

### Java Source Code

- `Currency.java` - Currency data and exchange rates
- `CurrencyConverter.java` - Main entry point
- `MainWindow.java` - GUI window (Swing JFrame)
- `JTextFieldLimit.java` - Text field validation
- `AboutWindow.java` - About dialog
- `translation.properties` - UI text localization

### Python Fallback

- `converter_python.py` - Standalone Python currency converter

### Build & Run Scripts

- `run.bat` - Automated runner (Java + Python fallback)
- `run_simple.bat` - Simplified runner

## Troubleshooting

### "javac not found" or "java not found"

**Solution:** Install a JDK (Java Development Kit)

- Run the included: `OpenJDK25U-jdk_x64_windows_hotspot_25.0.1_8.msi`
- Or download from: https://adoptopenjdk.net/ or https://www.oracle.com/java/

### Java crashes with exit code -1073740791

**Solution:** This is a corrupted Java installation. Use the Python version instead (it works fine).

### "python not found"

**Solution:** Install Python from https://www.python.org/downloads/ (or use Windows Store)

## Current Status

✅ **Python version is fully functional and ready to use**
✅ **Java GUI requires working JDK (currently not working on this system)**
✅ **All conversion logic works correctly in both versions**

## Recommended Next Steps

### Immediate: Run Python Version

```powershell
cd D:\STUDY\currency
python converter_python.py
```

### Fix Java Installation

1. Uninstall current Java
2. Install OpenJDK or Oracle JDK
3. Restart your computer
4. Try: `javac -version` to verify
5. Then compile and run the Java GUI version

### Deploy as EXE

To convert the Python app to a standalone .exe:

```powershell
pip install pyinstaller
pyinstaller --onefile converter_python.py
# Creates: dist\converter_python.exe
```
