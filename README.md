# Portfolio Tracker & Analysis Dashboard

A comprehensive portfolio tracking and analysis dashboard with Charles Schwab API integration. Track your investments with professional-grade metrics including Sharpe ratio, beta, alpha, volatility, and more.

![Portfolio Tracker](https://img.shields.io/badge/status-MVP-green)
![Python](https://img.shields.io/badge/python-3.9+-blue)
![React](https://img.shields.io/badge/react-18.2+-blue)
![FastAPI](https://img.shields.io/badge/fastapi-0.109+-green)

## Features

### Portfolio Analytics
- **Sharpe Ratio** - Risk-adjusted returns measurement
- **Beta** - Portfolio volatility vs market benchmark (S&P 500)
- **Alpha** - Excess returns beyond market performance
- **Volatility** - Annualized standard deviation
- **Max Drawdown** - Largest peak-to-trough decline
- **Total & Annualized Returns** - Performance tracking

### Dashboard Capabilities
- Real-time portfolio valuation
- Position-level gain/loss tracking
- Historical performance visualization
- Benchmark comparison (S&P 500)
- Interactive charts and KPI cards
- Mobile-responsive design

### Technology Stack

**Backend:**
- FastAPI for high-performance REST API
- Pandas & NumPy for analytics calculations
- yfinance for market data
- SQLAlchemy for data persistence
- Charles Schwab API integration

**Frontend:**
- React 18 with TypeScript
- Recharts for data visualization
- Vite for fast development
- Modern, dark-themed UI

## Project Structure

```
Core/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration management
│   ├── models.py            # Pydantic data models
│   ├── schwab_client.py     # Charles Schwab API client
│   ├── analytics.py         # Portfolio analytics engine
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment variables template
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── App.tsx          # Main application
│   │   ├── api.ts           # API client
│   │   ├── types.ts         # TypeScript types
│   │   └── main.tsx         # Entry point
│   ├── package.json         # Node dependencies
│   └── vite.config.ts       # Vite configuration
└── README.md
```

## Quick Start

### Prerequisites

- Python 3.9 or higher
- Node.js 18 or higher
- Charles Schwab API credentials (optional for MVP - uses mock data)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create environment file:
```bash
cp .env.example .env
```

5. Edit `.env` with your settings (optional - MVP works with defaults)

6. Start the backend server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The dashboard will be available at `http://localhost:3000`

## API Endpoints

### GET /api/dashboard
Get complete dashboard data including portfolio summary, metrics, and historical performance.

**Query Parameters:**
- `account_id` (optional): Schwab account ID (default: "123456789")
- `benchmark` (optional): Benchmark symbol (default: "SPY")

**Response:**
```json
{
  "summary": {
    "total_value": 150000.00,
    "total_gain_loss": 5000.00,
    "positions": [...]
  },
  "metrics": {
    "sharpe_ratio": 1.25,
    "beta": 0.95,
    "alpha": 2.5,
    "volatility": 18.5,
    "max_drawdown": -12.3
  },
  "historical": {
    "dates": [...],
    "portfolio_values": [...],
    "benchmark_values": [...]
  }
}
```

### GET /api/portfolio
Get current portfolio summary with positions.

### GET /api/metrics
Get portfolio performance metrics only.

### GET /health
Health check endpoint.

## Charles Schwab API Integration

To connect to your actual Charles Schwab account:

1. Register for API access at [https://developer.schwab.com/](https://developer.schwab.com/)

2. Create an application and obtain:
   - API Key (Client ID)
   - API Secret (Client Secret)
   - Callback URL

3. Update your `.env` file:
```env
SCHWAB_API_KEY=your_api_key_here
SCHWAB_API_SECRET=your_api_secret_here
SCHWAB_CALLBACK_URL=https://localhost:8000/callback
```

4. Implement OAuth flow in `schwab_client.py` (currently using mock data)

## Development

### Backend Development

Run with auto-reload:
```bash
cd backend
python main.py
```

### Frontend Development

Run with hot module replacement:
```bash
cd frontend
npm run dev
```

### Build for Production

Backend:
```bash
cd backend
pip install -r requirements.txt
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

Frontend:
```bash
cd frontend
npm run build
```

## Portfolio Metrics Explained

### Sharpe Ratio
Measures risk-adjusted returns. Higher is better. Above 1.0 is good, above 2.0 is excellent.

### Beta
Measures volatility vs market. 1.0 = same as market, >1.0 = more volatile, <1.0 = less volatile.

### Alpha
Excess return vs expected return based on beta. Positive alpha indicates outperformance.

### Volatility
Annualized standard deviation of returns. Lower indicates more stable returns.

### Max Drawdown
Largest peak-to-trough decline. Important for understanding downside risk.

## Current Limitations (MVP)

- Using mock data for Charles Schwab API (authentication not implemented)
- Using yfinance for historical price data as fallback
- Basic error handling
- No user authentication
- Single account support
- No transaction history tracking

## Roadmap

- [ ] Full Charles Schwab OAuth implementation
- [ ] Multiple account support
- [ ] User authentication and sessions
- [ ] Transaction history and tax reporting
- [ ] Custom benchmark selection
- [ ] Portfolio optimization suggestions
- [ ] Email alerts for significant changes
- [ ] Mobile app

## Contributing

This is a personal project for AI experimentation. Feel free to fork and adapt for your needs.

## License

MIT License - See LICENSE file for details

## Disclaimer

This software is for informational purposes only. It does not constitute financial advice. Always consult with a qualified financial advisor before making investment decisions.
