"""
Portfolio Analytics Engine

Calculates key portfolio metrics including:
- Sharpe Ratio
- Beta
- Alpha
- Volatility
- Max Drawdown
- Returns
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from datetime import datetime, timedelta
import yfinance as yf
import logging

logger = logging.getLogger(__name__)


class PortfolioAnalytics:
    """Calculate portfolio performance metrics."""

    def __init__(self, risk_free_rate: float = 4.5):
        """
        Initialize analytics engine.

        Args:
            risk_free_rate: Annual risk-free rate as percentage (default 4.5%)
        """
        self.risk_free_rate = risk_free_rate / 100  # Convert to decimal

    def fetch_historical_data(
        self,
        symbols: List[str],
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> pd.DataFrame:
        """
        Fetch historical price data for symbols.

        Args:
            symbols: List of stock symbols
            start_date: Start date for historical data
            end_date: End date for historical data

        Returns:
            DataFrame with historical adjusted close prices
        """
        if start_date is None:
            start_date = datetime.now() - timedelta(days=365)
        if end_date is None:
            end_date = datetime.now()

        try:
            data = yf.download(
                symbols,
                start=start_date,
                end=end_date,
                progress=False
            )['Adj Close']

            if isinstance(data, pd.Series):
                data = data.to_frame(name=symbols[0])

            return data
        except Exception as e:
            logger.error(f"Error fetching historical data: {e}")
            return pd.DataFrame()

    def calculate_returns(self, prices: pd.DataFrame) -> pd.DataFrame:
        """Calculate daily returns from prices."""
        return prices.pct_change().dropna()

    def calculate_portfolio_returns(
        self,
        positions: Dict[str, float],
        prices: pd.DataFrame
    ) -> pd.Series:
        """
        Calculate portfolio returns based on positions.

        Args:
            positions: Dict mapping symbol to weight (0-1)
            prices: DataFrame of historical prices

        Returns:
            Series of portfolio returns
        """
        returns = self.calculate_returns(prices)

        # Calculate weighted returns
        portfolio_returns = pd.Series(0, index=returns.index)
        for symbol, weight in positions.items():
            if symbol in returns.columns:
                portfolio_returns += returns[symbol] * weight

        return portfolio_returns

    def calculate_sharpe_ratio(
        self,
        returns: pd.Series,
        periods_per_year: int = 252
    ) -> float:
        """
        Calculate annualized Sharpe ratio.

        Args:
            returns: Series of portfolio returns
            periods_per_year: Trading periods per year (252 for daily)

        Returns:
            Sharpe ratio
        """
        if len(returns) == 0:
            return 0.0

        excess_returns = returns - (self.risk_free_rate / periods_per_year)
        if excess_returns.std() == 0:
            return 0.0

        sharpe = np.sqrt(periods_per_year) * excess_returns.mean() / excess_returns.std()
        return float(sharpe)

    def calculate_beta(
        self,
        portfolio_returns: pd.Series,
        benchmark_returns: pd.Series
    ) -> float:
        """
        Calculate portfolio beta relative to benchmark.

        Args:
            portfolio_returns: Portfolio return series
            benchmark_returns: Benchmark return series

        Returns:
            Beta value
        """
        if len(portfolio_returns) == 0 or len(benchmark_returns) == 0:
            return 1.0

        # Align the series
        aligned = pd.DataFrame({
            'portfolio': portfolio_returns,
            'benchmark': benchmark_returns
        }).dropna()

        if len(aligned) < 2:
            return 1.0

        covariance = aligned['portfolio'].cov(aligned['benchmark'])
        benchmark_variance = aligned['benchmark'].var()

        if benchmark_variance == 0:
            return 1.0

        beta = covariance / benchmark_variance
        return float(beta)

    def calculate_alpha(
        self,
        portfolio_returns: pd.Series,
        benchmark_returns: pd.Series,
        beta: float,
        periods_per_year: int = 252
    ) -> float:
        """
        Calculate Jensen's alpha.

        Args:
            portfolio_returns: Portfolio return series
            benchmark_returns: Benchmark return series
            beta: Portfolio beta
            periods_per_year: Trading periods per year

        Returns:
            Annualized alpha
        """
        if len(portfolio_returns) == 0 or len(benchmark_returns) == 0:
            return 0.0

        portfolio_return = portfolio_returns.mean() * periods_per_year
        benchmark_return = benchmark_returns.mean() * periods_per_year

        alpha = portfolio_return - (self.risk_free_rate + beta * (benchmark_return - self.risk_free_rate))
        return float(alpha)

    def calculate_volatility(
        self,
        returns: pd.Series,
        periods_per_year: int = 252
    ) -> float:
        """
        Calculate annualized volatility (standard deviation).

        Args:
            returns: Return series
            periods_per_year: Trading periods per year

        Returns:
            Annualized volatility
        """
        if len(returns) == 0:
            return 0.0

        volatility = returns.std() * np.sqrt(periods_per_year)
        return float(volatility)

    def calculate_max_drawdown(self, returns: pd.Series) -> float:
        """
        Calculate maximum drawdown.

        Args:
            returns: Return series

        Returns:
            Maximum drawdown as a percentage
        """
        if len(returns) == 0:
            return 0.0

        cumulative = (1 + returns).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max

        max_dd = drawdown.min()
        return float(max_dd * 100)  # Convert to percentage

    def calculate_total_return(self, returns: pd.Series) -> float:
        """
        Calculate total cumulative return.

        Args:
            returns: Return series

        Returns:
            Total return as percentage
        """
        if len(returns) == 0:
            return 0.0

        total_return = (1 + returns).prod() - 1
        return float(total_return * 100)

    def calculate_annualized_return(
        self,
        returns: pd.Series,
        periods_per_year: int = 252
    ) -> float:
        """
        Calculate annualized return.

        Args:
            returns: Return series
            periods_per_year: Trading periods per year

        Returns:
            Annualized return as percentage
        """
        if len(returns) == 0:
            return 0.0

        total_return = (1 + returns).prod()
        n_periods = len(returns)
        years = n_periods / periods_per_year

        if years == 0:
            return 0.0

        annualized = (total_return ** (1 / years)) - 1
        return float(annualized * 100)

    def calculate_all_metrics(
        self,
        portfolio_returns: pd.Series,
        benchmark_symbol: str = "SPY"
    ) -> Dict:
        """
        Calculate all portfolio metrics.

        Args:
            portfolio_returns: Portfolio return series
            benchmark_symbol: Benchmark symbol (default SPY)

        Returns:
            Dictionary of all metrics
        """
        # Fetch benchmark data
        start_date = portfolio_returns.index[0] if len(portfolio_returns) > 0 else datetime.now() - timedelta(days=365)
        end_date = portfolio_returns.index[-1] if len(portfolio_returns) > 0 else datetime.now()

        benchmark_prices = self.fetch_historical_data([benchmark_symbol], start_date, end_date)
        benchmark_returns = self.calculate_returns(benchmark_prices).squeeze()

        # Align portfolio and benchmark returns
        aligned = pd.DataFrame({
            'portfolio': portfolio_returns,
            'benchmark': benchmark_returns
        }).dropna()

        port_returns = aligned['portfolio']
        bench_returns = aligned['benchmark']

        # Calculate metrics
        beta = self.calculate_beta(port_returns, bench_returns)
        sharpe = self.calculate_sharpe_ratio(port_returns)
        alpha = self.calculate_alpha(port_returns, bench_returns, beta)
        volatility = self.calculate_volatility(port_returns)
        max_drawdown = self.calculate_max_drawdown(port_returns)
        total_return = self.calculate_total_return(port_returns)
        annualized_return = self.calculate_annualized_return(port_returns)

        return {
            "sharpe_ratio": round(sharpe, 2),
            "beta": round(beta, 2),
            "alpha": round(alpha, 2),
            "volatility": round(volatility * 100, 2),  # As percentage
            "max_drawdown": round(max_drawdown, 2),
            "total_return": round(total_return, 2),
            "annualized_return": round(annualized_return, 2)
        }
