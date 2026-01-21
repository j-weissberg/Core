from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime


class Position(BaseModel):
    """Individual position in portfolio."""
    symbol: str
    quantity: float
    average_cost: float
    current_price: float
    market_value: float
    unrealized_gain_loss: float
    unrealized_gain_loss_percent: float


class PortfolioSummary(BaseModel):
    """Overall portfolio summary."""
    total_value: float
    total_cost_basis: float
    total_gain_loss: float
    total_gain_loss_percent: float
    cash_balance: float
    positions: List[Position]
    as_of: datetime = Field(default_factory=datetime.utcnow)


class PortfolioMetrics(BaseModel):
    """Portfolio performance metrics and KPIs."""
    sharpe_ratio: float
    beta: float
    alpha: float
    volatility: float  # Annualized standard deviation
    max_drawdown: float
    total_return: float
    annualized_return: float
    win_rate: Optional[float] = None
    avg_win: Optional[float] = None
    avg_loss: Optional[float] = None


class HistoricalPerformance(BaseModel):
    """Historical performance data."""
    dates: List[str]
    portfolio_values: List[float]
    benchmark_values: List[float]
    returns: List[float]


class DashboardData(BaseModel):
    """Complete dashboard data response."""
    summary: PortfolioSummary
    metrics: PortfolioMetrics
    historical: HistoricalPerformance
    last_updated: datetime = Field(default_factory=datetime.utcnow)
