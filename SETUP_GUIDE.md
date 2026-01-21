# Setup Guide for Portfolio Tracker Dashboard

This guide will help you get the Portfolio Tracker up and running quickly.

## Table of Contents
- [System Requirements](#system-requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Troubleshooting](#troubleshooting)

## System Requirements

### Minimum Requirements
- **Python**: 3.9 or higher
- **Node.js**: 18.0 or higher
- **npm**: 9.0 or higher
- **RAM**: 4GB minimum
- **Disk Space**: 500MB free space

### Recommended
- **Python**: 3.11+
- **Node.js**: 20.0+
- **RAM**: 8GB
- **OS**: Linux, macOS, or Windows 10/11

## Installation

### Step 1: Clone or Download the Repository

If you have git:
```bash
git clone <repository-url>
cd Core
```

### Step 2: Backend Setup

#### 2.1 Create Python Virtual Environment

**On macOS/Linux:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
```

#### 2.2 Install Python Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- FastAPI - Web framework
- Uvicorn - ASGI server
- Pandas & NumPy - Data processing
- yfinance - Market data
- And other dependencies

#### 2.3 Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` if needed. The default values work for the MVP.

### Step 3: Frontend Setup

#### 3.1 Install Node Dependencies

Open a new terminal (keep backend terminal open):

```bash
cd frontend
npm install
```

This will install:
- React - UI framework
- TypeScript - Type safety
- Recharts - Data visualization
- Vite - Build tool
- And other dependencies

## Configuration

### Backend Configuration (backend/.env)

```env
# Charles Schwab API (Optional for MVP)
SCHWAB_API_KEY=your_api_key_here
SCHWAB_API_SECRET=your_api_secret_here
SCHWAB_CALLBACK_URL=https://localhost:8000/callback

# Application Settings
ENVIRONMENT=development
DEBUG=true
PORT=8000

# Database
DATABASE_URL=sqlite+aiosqlite:///./portfolio.db

# Analytics Settings
RISK_FREE_RATE=4.5  # Current risk-free rate (%)
```

### Frontend Configuration

The frontend is configured via `frontend/vite.config.ts`. No changes needed for development.

## Running the Application

### Option 1: Run Both Services Separately (Recommended for Development)

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python main.py
```

You should see:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

You should see:
```
  VITE v5.0.11  ready in XXX ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

### Option 2: Quick Start Script

Create a `start.sh` script (macOS/Linux):

```bash
#!/bin/bash

# Start backend
cd backend
source venv/bin/activate
python main.py &
BACKEND_PID=$!

# Start frontend
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo "Backend PID: $BACKEND_PID"
echo "Frontend PID: $FRONTEND_PID"
echo "Press Ctrl+C to stop both services"

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID" EXIT
wait
```

Make it executable:
```bash
chmod +x start.sh
./start.sh
```

## Accessing the Dashboard

Once both services are running:

1. Open your browser
2. Navigate to `http://localhost:3000`
3. You should see the Portfolio Tracker dashboard with:
   - KPI metrics (Sharpe ratio, beta, alpha, etc.)
   - Performance chart
   - Positions table

## Troubleshooting

### Backend Issues

#### Port 8000 Already in Use
```bash
# Find and kill the process using port 8000
lsof -ti:8000 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :8000   # Windows (find PID, then kill)
```

#### Python Module Not Found
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

#### yfinance SSL/Certificate Errors
This can happen on corporate networks. Try:
```bash
pip install --upgrade yfinance certifi
```

### Frontend Issues

#### Port 3000 Already in Use
Edit `frontend/vite.config.ts` and change the port:
```typescript
server: {
  port: 3001,  // Change to different port
  ...
}
```

#### npm install Fails
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and try again
rm -rf node_modules
npm install
```

#### CORS Errors in Browser
Make sure the backend is running on port 8000. Check the proxy configuration in `frontend/vite.config.ts`.

### Data Issues

#### No Historical Data Shown
- Check your internet connection
- yfinance may be rate-limited
- Try refreshing after a few minutes

#### Metrics Show as 0 or NaN
- This happens with insufficient historical data
- Make sure yfinance can fetch data for all symbols
- Check backend logs for errors

## Verifying Installation

### Test Backend API

```bash
# Test health endpoint
curl http://localhost:8000/health

# Test dashboard endpoint
curl http://localhost:8000/api/dashboard
```

### Test Frontend

Open browser to `http://localhost:3000` and verify:
- [ ] Page loads without errors
- [ ] Metrics cards display values
- [ ] Performance chart renders
- [ ] Positions table shows data

## Next Steps

1. **Explore the Dashboard**: Familiarize yourself with the metrics
2. **Read the Documentation**: Check README.md for detailed info
3. **Configure Schwab API**: Set up real API integration
4. **Customize**: Modify the code to fit your needs

## Getting Help

If you encounter issues:

1. Check the logs in both terminal windows
2. Review this troubleshooting section
3. Check GitHub issues (if applicable)
4. Verify all prerequisites are met

## Performance Tips

- **Backend**: Use production ASGI server (gunicorn/uvicorn) for better performance
- **Frontend**: Build for production (`npm run build`) for faster loading
- **Database**: For larger portfolios, consider PostgreSQL instead of SQLite
- **Caching**: Implement Redis for caching market data

## Security Notes

- Never commit `.env` files with real credentials
- Use HTTPS in production
- Implement proper authentication before deploying
- Keep dependencies updated for security patches

---

**Ready to start tracking your portfolio!**
