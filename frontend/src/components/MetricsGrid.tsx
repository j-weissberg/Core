import React from 'react';
import { PortfolioMetrics, PortfolioSummary } from '../types';
import {
  TrendingUp,
  Activity,
  Target,
  AlertCircle,
  DollarSign,
  Percent,
  BarChart3,
  TrendingDown,
} from 'lucide-react';

interface MetricsGridProps {
  metrics: PortfolioMetrics;
  summary: PortfolioSummary;
}

const MetricsGrid: React.FC<MetricsGridProps> = ({ metrics, summary }) => {
  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 2,
    }).format(value);
  };

  const formatPercent = (value: number) => {
    const sign = value >= 0 ? '+' : '';
    return `${sign}${value.toFixed(2)}%`;
  };

  const formatNumber = (value: number, decimals: number = 2) => {
    return value.toFixed(decimals);
  };

  const getValueClass = (value: number) => {
    if (value > 0) return 'positive';
    if (value < 0) return 'negative';
    return '';
  };

  return (
    <div className="metrics-grid">
      <div className="metric-card">
        <div className="metric-header">
          <DollarSign className="metric-icon" size={20} />
          <span className="metric-label">Total Value</span>
        </div>
        <div className="metric-value">{formatCurrency(summary.total_value)}</div>
        <div className="metric-subtitle">
          {formatPercent(summary.total_gain_loss_percent)} all time
        </div>
      </div>

      <div className="metric-card">
        <div className="metric-header">
          <TrendingUp className="metric-icon" size={20} />
          <span className="metric-label">Total Return</span>
        </div>
        <div className={`metric-value ${getValueClass(summary.total_gain_loss)}`}>
          {formatCurrency(summary.total_gain_loss)}
        </div>
        <div className="metric-subtitle">
          {formatPercent(summary.total_gain_loss_percent)}
        </div>
      </div>

      <div className="metric-card">
        <div className="metric-header">
          <BarChart3 className="metric-icon" size={20} />
          <span className="metric-label">Sharpe Ratio</span>
        </div>
        <div className="metric-value">{formatNumber(metrics.sharpe_ratio)}</div>
        <div className="metric-subtitle">Risk-adjusted return</div>
      </div>

      <div className="metric-card">
        <div className="metric-header">
          <Activity className="metric-icon" size={20} />
          <span className="metric-label">Beta</span>
        </div>
        <div className="metric-value">{formatNumber(metrics.beta)}</div>
        <div className="metric-subtitle">vs S&P 500</div>
      </div>

      <div className="metric-card">
        <div className="metric-header">
          <Target className="metric-icon" size={20} />
          <span className="metric-label">Alpha</span>
        </div>
        <div className={`metric-value ${getValueClass(metrics.alpha)}`}>
          {formatPercent(metrics.alpha)}
        </div>
        <div className="metric-subtitle">Excess return</div>
      </div>

      <div className="metric-card">
        <div className="metric-header">
          <Percent className="metric-icon" size={20} />
          <span className="metric-label">Volatility</span>
        </div>
        <div className="metric-value">{formatPercent(metrics.volatility)}</div>
        <div className="metric-subtitle">Annualized</div>
      </div>

      <div className="metric-card">
        <div className="metric-header">
          <TrendingDown className="metric-icon" size={20} />
          <span className="metric-label">Max Drawdown</span>
        </div>
        <div className="metric-value negative">
          {formatPercent(metrics.max_drawdown)}
        </div>
        <div className="metric-subtitle">Largest decline</div>
      </div>

      <div className="metric-card">
        <div className="metric-header">
          <AlertCircle className="metric-icon" size={20} />
          <span className="metric-label">Annualized Return</span>
        </div>
        <div className={`metric-value ${getValueClass(metrics.annualized_return)}`}>
          {formatPercent(metrics.annualized_return)}
        </div>
        <div className="metric-subtitle">Year over year</div>
      </div>
    </div>
  );
};

export default MetricsGrid;
