@echo off
REM Portfolio Tracker Startup Script for Windows

echo ========================================
echo  Portfolio Tracker Dashboard
echo ========================================
echo.

REM Check if we're in the right directory
if not exist "backend" (
    echo Error: backend directory not found
    echo Please run this script from the Core directory
    pause
    exit /b 1
)

if not exist "frontend" (
    echo Error: frontend directory not found
    echo Please run this script from the Core directory
    pause
    exit /b 1
)

echo Starting backend server...
start "Portfolio Backend" cmd /k "cd backend && venv\Scripts\activate && python main.py"

timeout /t 3 /nobreak > nul

echo Starting frontend dashboard...
start "Portfolio Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo  Portfolio Tracker is starting!
echo ========================================
echo.
echo Dashboard:  http://localhost:3000
echo API:        http://localhost:8000
echo API Docs:   http://localhost:8000/docs
echo.
echo Two terminal windows have opened.
echo Close both windows to stop the services.
echo.
pause
