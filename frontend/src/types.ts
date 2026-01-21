export interface Position {
  symbol: string;
  quantity: number;
  average_cost: number;
  current_price: number;
  market_value: number;
  unrealized_gain_loss: number;
  unrealized_gain_loss_percent: number;
}

export interface PortfolioSummary {
  total_value: number;
  total_cost_basis: number;
  total_gain_loss: number;
  total_gain_loss_percent: number;
  cash_balance: number;
  positions: Position[];
  as_of: string;
}

export interface PortfolioMetrics {
  sharpe_ratio: number;
  beta: number;
  alpha: number;
  volatility: number;
  max_drawdown: number;
  total_return: number;
  annualized_return: number;
}

export interface HistoricalPerformance {
  dates: string[];
  portfolio_values: number[];
  benchmark_values: number[];
  returns: number[];
}

export interface DashboardData {
  summary: PortfolioSummary;
  metrics: PortfolioMetrics;
  historical: HistoricalPerformance;
  last_updated: string;
}
