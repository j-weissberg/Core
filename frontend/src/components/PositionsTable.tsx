import React from 'react';
import { Position } from '../types';

interface PositionsTableProps {
  positions: Position[];
}

const PositionsTable: React.FC<PositionsTableProps> = ({ positions }) => {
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

  const getValueClass = (value: number) => {
    if (value > 0) return 'positive-value';
    if (value < 0) return 'negative-value';
    return '';
  };

  return (
    <div className="positions-table">
      <h2>Positions</h2>
      <table>
        <thead>
          <tr>
            <th>Symbol</th>
            <th>Quantity</th>
            <th>Avg Cost</th>
            <th>Current Price</th>
            <th>Market Value</th>
            <th>Gain/Loss</th>
            <th>Gain/Loss %</th>
          </tr>
        </thead>
        <tbody>
          {positions.map((position) => (
            <tr key={position.symbol}>
              <td className="symbol">{position.symbol}</td>
              <td>{position.quantity.toFixed(2)}</td>
              <td>{formatCurrency(position.average_cost)}</td>
              <td>{formatCurrency(position.current_price)}</td>
              <td>{formatCurrency(position.market_value)}</td>
              <td className={getValueClass(position.unrealized_gain_loss)}>
                {formatCurrency(position.unrealized_gain_loss)}
              </td>
              <td className={getValueClass(position.unrealized_gain_loss_percent)}>
                {formatPercent(position.unrealized_gain_loss_percent)}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default PositionsTable;
