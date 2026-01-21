#!/bin/bash

# Portfolio Tracker Startup Script
# This script starts both backend and frontend services

echo "🚀 Starting Portfolio Tracker Dashboard..."
echo ""

# Check if we're in the right directory
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "❌ Error: Please run this script from the Core directory"
    exit 1
fi

# Start backend in background
echo "📊 Starting backend API server..."
cd backend

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "⚙️  Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate
python main.py &
BACKEND_PID=$!
echo "✅ Backend started (PID: $BACKEND_PID) on http://localhost:8000"

cd ..

# Start frontend in background
echo "🎨 Starting frontend dashboard..."
cd frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "⚙️  Installing frontend dependencies (this may take a minute)..."
    npm install
fi

npm run dev &
FRONTEND_PID=$!
echo "✅ Frontend started (PID: $FRONTEND_PID) on http://localhost:3000"

cd ..

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✨ Portfolio Tracker is running!"
echo ""
echo "📱 Dashboard:  http://localhost:3000"
echo "🔧 API:        http://localhost:8000"
echo "📖 API Docs:   http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both services"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ All services stopped"
    exit 0
}

# Trap Ctrl+C
trap cleanup INT TERM

# Wait for both processes
wait
