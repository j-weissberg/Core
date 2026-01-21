"""
Portfolio Tracker API

FastAPI backend for portfolio tracking and analysis.
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Optional
import logging
from datetime import datetime, timedelta
import pandas as pd

from config import Settings, get_settings
from models import (
    PortfolioSummary,
    PortfolioMetrics,
    HistoricalPerformance,
    DashboardData,
    Position
)
from schwab_client import SchwabAPIClient
from analytics import PortfolioAnalytics

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Portfolio Tracker API",
    description="API for tracking and analyzing investment portfolios",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Dependency to get Schwab client
def get_schwab_client(settings: Settings = Depends(get_settings)) -> SchwabAPIClient:
    """Get Schwab API client instance."""
    return SchwabAPIClient(
        api_key=settings.schwab_api_key,
        api_secret=settings.schwab_api_secret,
        callback_url=settings.schwab_callback_url
    )


# Dependency to get analytics engine
def get_analytics(settings: Settings = Depends(get_settings)) -> PortfolioAnalytics:
    """Get portfolio analytics engine."""
    return PortfolioAnalytics(risk_free_rate=settings.risk_free_rate)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Portfolio Tracker API",
        "version": "1.0.0",
        "endpoints": {
            "dashboard": "/api/dashboard",
            "portfolio": "/api/portfolio",
            "metrics": "/api/metrics",
            "health": "/health"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "timestamp": datetime.utcnow()}


@app.get("/api/portfolio", response_model=PortfolioSummary)
async def get_portfolio(
    account_id: str = "123456789",
    client: SchwabAPIClient = Depends(get_schwab_client)
):
    """
    Get current portfolio summary.

    Args:
        account_id: Schwab account ID

    Returns:
        Portfolio summary with all positions
    """
    try:
        # Get account data from Schwab
        account_data = await client.get_account_info(account_id)
        securities_account = account_data.get("securitiesAccount", {})

        # Extract balances
        balances = securities_account.get("currentBalances", {})
        total_value = balances.get("liquidationValue", 0)
        cash_balance = balances.get("cashBalance", 0)

        # Extract positions
        positions_data = securities_account.get("positions", [])
        positions = []

        total_cost_basis = 0
        for pos in positions_data:
            instrument = pos.get("instrument", {})
            symbol = instrument.get("symbol", "")
            quantity = pos.get("longQuantity", 0)
            avg_price = pos.get("averagePrice", 0)
            market_value = pos.get("marketValue", 0)

            cost_basis = quantity * avg_price
            total_cost_basis += cost_basis

            unrealized_gl = market_value - cost_basis
            unrealized_gl_pct = (unrealized_gl / cost_basis * 100) if cost_basis > 0 else 0

            # Get current price
            current_price = market_value / quantity if quantity > 0 else 0

            positions.append(Position(
                symbol=symbol,
                quantity=quantity,
                average_cost=avg_price,
                current_price=current_price,
                market_value=market_value,
                unrealized_gain_loss=unrealized_gl,
                unrealized_gain_loss_percent=unrealized_gl_pct
            ))

        # Calculate total gain/loss
        total_invested = total_cost_basis + cash_balance
        total_gain_loss = total_value - total_invested
        total_gain_loss_pct = (total_gain_loss / total_invested * 100) if total_invested > 0 else 0

        return PortfolioSummary(
            total_value=total_value,
            total_cost_basis=total_cost_basis,
            total_gain_loss=total_gain_loss,
            total_gain_loss_percent=total_gain_loss_pct,
            cash_balance=cash_balance,
            positions=positions
        )

    except Exception as e:
        logger.error(f"Error fetching portfolio: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/metrics", response_model=PortfolioMetrics)
async def get_metrics(
    account_id: str = "123456789",
    benchmark: str = "SPY",
    client: SchwabAPIClient = Depends(get_schwab_client),
    analytics: PortfolioAnalytics = Depends(get_analytics)
):
    """
    Get portfolio performance metrics.

    Args:
        account_id: Schwab account ID
        benchmark: Benchmark symbol (default SPY)

    Returns:
        Portfolio metrics including Sharpe ratio, beta, etc.
    """
    try:
        # Get current portfolio
        account_data = await client.get_account_info(account_id)
        securities_account = account_data.get("securitiesAccount", {})
        positions_data = securities_account.get("positions", [])

        # Extract symbols and calculate weights
        symbols = []
        total_value = 0
        position_values = {}

        for pos in positions_data:
            symbol = pos.get("instrument", {}).get("symbol", "")
            market_value = pos.get("marketValue", 0)
            symbols.append(symbol)
            position_values[symbol] = market_value
            total_value += market_value

        if total_value == 0:
            raise HTTPException(status_code=400, detail="Portfolio has no positions")

        # Calculate position weights
        weights = {symbol: value / total_value for symbol, value in position_values.items()}

        # Fetch historical data for portfolio
        end_date = datetime.now()
        start_date = end_date - timedelta(days=365)

        historical_prices = analytics.fetch_historical_data(symbols, start_date, end_date)

        if historical_prices.empty:
            raise HTTPException(status_code=500, detail="Could not fetch historical data")

        # Calculate portfolio returns
        portfolio_returns = analytics.calculate_portfolio_returns(weights, historical_prices)

        # Calculate all metrics
        metrics = analytics.calculate_all_metrics(portfolio_returns, benchmark)

        return PortfolioMetrics(**metrics)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error calculating metrics: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/dashboard", response_model=DashboardData)
async def get_dashboard(
    account_id: str = "123456789",
    benchmark: str = "SPY",
    client: SchwabAPIClient = Depends(get_schwab_client),
    analytics: PortfolioAnalytics = Depends(get_analytics)
):
    """
    Get complete dashboard data.

    Args:
        account_id: Schwab account ID
        benchmark: Benchmark symbol

    Returns:
        Complete dashboard data including summary, metrics, and historical performance
    """
    try:
        # Get portfolio summary
        portfolio = await get_portfolio(account_id, client)

        # Get metrics
        metrics = await get_metrics(account_id, benchmark, client, analytics)

        # Get historical performance
        symbols = [pos.symbol for pos in portfolio.positions]
        weights = {
            pos.symbol: pos.market_value / portfolio.total_value
            for pos in portfolio.positions
        }

        end_date = datetime.now()
        start_date = end_date - timedelta(days=365)

        # Fetch historical data
        historical_prices = analytics.fetch_historical_data(symbols, start_date, end_date)
        benchmark_prices = analytics.fetch_historical_data([benchmark], start_date, end_date)

        # Calculate portfolio values over time
        portfolio_returns = analytics.calculate_portfolio_returns(weights, historical_prices)
        portfolio_cumulative = (1 + portfolio_returns).cumprod()

        # Scale to current portfolio value
        portfolio_values = portfolio_cumulative * portfolio.total_value / portfolio_cumulative.iloc[-1]

        # Calculate benchmark values
        benchmark_returns = analytics.calculate_returns(benchmark_prices).squeeze()
        benchmark_cumulative = (1 + benchmark_returns).cumprod()

        # Align dates
        aligned = pd.DataFrame({
            'portfolio': portfolio_values,
            'benchmark': benchmark_cumulative
        }).dropna()

        historical = HistoricalPerformance(
            dates=[d.strftime("%Y-%m-%d") for d in aligned.index],
            portfolio_values=aligned['portfolio'].tolist(),
            benchmark_values=aligned['benchmark'].tolist(),
            returns=portfolio_returns.tolist()
        )

        return DashboardData(
            summary=portfolio,
            metrics=metrics,
            historical=historical
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching dashboard data: {e}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    settings = get_settings()
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=settings.port,
        reload=settings.debug
    )
