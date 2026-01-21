import React from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';
import { HistoricalPerformance } from '../types';

interface PerformanceChartProps {
  historical: HistoricalPerformance;
}

const PerformanceChart: React.FC<PerformanceChartProps> = ({ historical }) => {
  const data = historical.dates.map((date, index) => ({
    date: new Date(date).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
    }),
    portfolio: historical.portfolio_values[index],
    benchmark: historical.benchmark_values[index],
  }));

  // Normalize benchmark to start at same value as portfolio
  if (data.length > 0) {
    const initialPortfolio = data[0].portfolio;
    const initialBenchmark = data[0].benchmark;
    const scale = initialPortfolio / initialBenchmark;

    data.forEach((d) => {
      d.benchmark = d.benchmark * scale;
    });
  }

  return (
    <div className="chart-container">
      <h2>Portfolio Performance</h2>
      <ResponsiveContainer width="100%" height={400}>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" stroke="#2d3748" />
          <XAxis
            dataKey="date"
            stroke="#8899a6"
            tick={{ fill: '#8899a6' }}
            interval="preserveStartEnd"
          />
          <YAxis
            stroke="#8899a6"
            tick={{ fill: '#8899a6' }}
            tickFormatter={(value) =>
              new Intl.NumberFormat('en-US', {
                style: 'currency',
                currency: 'USD',
                minimumFractionDigits: 0,
              }).format(value)
            }
          />
          <Tooltip
            contentStyle={{
              backgroundColor: '#1a1f2e',
              border: '1px solid #2d3748',
              borderRadius: '8px',
              color: '#e1e8ed',
            }}
            formatter={(value: number) =>
              new Intl.NumberFormat('en-US', {
                style: 'currency',
                currency: 'USD',
              }).format(value)
            }
          />
          <Legend wrapperStyle={{ color: '#e1e8ed' }} />
          <Line
            type="monotone"
            dataKey="portfolio"
            stroke="#4299e1"
            strokeWidth={2}
            dot={false}
            name="Portfolio"
          />
          <Line
            type="monotone"
            dataKey="benchmark"
            stroke="#8899a6"
            strokeWidth={2}
            dot={false}
            strokeDasharray="5 5"
            name="S&P 500"
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default PerformanceChart;
