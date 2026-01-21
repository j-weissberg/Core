# Quick Start Guide

Get your Portfolio Tracker running in 3 simple steps!

## Prerequisites

Make sure you have installed:
- **Python 3.9+** - Check with: `python --version` or `python3 --version`
- **Node.js 18+** - Check with: `node --version`
- **npm** - Check with: `npm --version`

## First Time Setup

Run these commands only once:

### 1. Install Backend Dependencies
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cd ..
```

### 2. Install Frontend Dependencies
```bash
cd frontend
npm install
cd ..
```

## Start the Application

### Easy Method: Use the Startup Script

**On macOS/Linux:**
```bash
./start.sh
```

**On Windows:**
```bash
start.bat
```

The script will:
- ✅ Start the backend API server
- ✅ Start the frontend dashboard
- ✅ Open on the correct ports

### Manual Method: Two Terminals

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

## Access the Dashboard

Once both services are running, open your browser:

🌐 **Dashboard:** http://localhost:3000

You should see:
- 8 KPI metric cards (Sharpe Ratio, Beta, Alpha, etc.)
- Performance chart comparing your portfolio vs S&P 500
- Positions table with all your holdings

## What You'll See

The MVP includes **mock data** with a sample portfolio:
- 100 shares of AAPL
- 50 shares of MSFT
- 75 shares of GOOGL
- $5,000 cash
- **Total Portfolio Value:** ~$150,000

The metrics are calculated using **real historical price data** from Yahoo Finance.

## Additional Endpoints

While the dashboard is running, you can also access:

- 📊 **API Root:** http://localhost:8000
- 📚 **API Documentation:** http://localhost:8000/docs (Interactive Swagger UI)
- ❤️ **Health Check:** http://localhost:8000/health

## Stopping the Application

### If Using Startup Script:
Press `Ctrl+C` in the terminal

### If Using Manual Method:
Press `Ctrl+C` in both terminal windows

## Troubleshooting

### Port Already in Use

**Backend (port 8000):**
```bash
# Find and kill process on port 8000
lsof -ti:8000 | xargs kill -9  # macOS/Linux
```

**Frontend (port 3000):**
```bash
# Find and kill process on port 3000
lsof -ti:3000 | xargs kill -9  # macOS/Linux
```

### Python/Node Not Found

Make sure you have the prerequisites installed:
```bash
python --version  # Should be 3.9+
node --version    # Should be 18+
npm --version     # Should be 9+
```

### Dependencies Installation Fails

Try clearing caches:
```bash
# Python
pip cache purge
pip install -r requirements.txt

# Node
npm cache clean --force
rm -rf node_modules
npm install
```

### "Connection Refused" in Browser

Make sure both backend AND frontend are running. Check both terminals for errors.

## Next Steps

1. ✅ Explore the dashboard and familiarize yourself with the metrics
2. ✅ Check out the full documentation in `README.md`
3. ✅ Read `SETUP_GUIDE.md` for detailed troubleshooting
4. ✅ When ready, configure Charles Schwab API credentials to connect your real account

## Need Help?

- Full documentation: `README.md`
- Detailed setup guide: `SETUP_GUIDE.md`
- Check backend logs in Terminal 1
- Check frontend logs in Terminal 2

---

**Happy tracking!** 📈
