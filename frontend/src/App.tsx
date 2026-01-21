import React, { useEffect, useState } from 'react';
import { RefreshCw } from 'lucide-react';
import './App.css';
import { getDashboardData } from './api';
import { DashboardData } from './types';
import MetricsGrid from './components/MetricsGrid';
import PerformanceChart from './components/PerformanceChart';
import PositionsTable from './components/PositionsTable';

function App() {
  const [data, setData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [refreshing, setRefreshing] = useState(false);

  const fetchData = async () => {
    try {
      setError(null);
      const dashboardData = await getDashboardData();
      setData(dashboardData);
    } catch (err) {
      console.error('Error fetching dashboard data:', err);
      setError(
        err instanceof Error
          ? err.message
          : 'Failed to load dashboard data. Make sure the backend server is running on port 8000.'
      );
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const handleRefresh = () => {
    setRefreshing(true);
    fetchData();
  };

  const formatDateTime = (dateString: string) => {
    return new Date(dateString).toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  if (loading) {
    return (
      <div className="app">
        <header className="header">
          <h1>Portfolio Tracker</h1>
          <p>Loading your portfolio data...</p>
        </header>
        <div className="loading">Loading dashboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="app">
        <header className="header">
          <h1>Portfolio Tracker</h1>
        </header>
        <div className="error">
          <h2>Error Loading Dashboard</h2>
          <p>{error}</p>
          <button onClick={handleRefresh} style={{ marginTop: '1rem' }}>
            Try Again
          </button>
        </div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="app">
        <header className="header">
          <h1>Portfolio Tracker</h1>
        </header>
        <div className="loading">No data available</div>
      </div>
    );
  }

  return (
    <div className="app">
      <header className="header">
        <h1>Portfolio Tracker</h1>
        <p>Last updated: {formatDateTime(data.last_updated)}</p>
      </header>

      <div className="dashboard">
        <button
          className="refresh-button"
          onClick={handleRefresh}
          disabled={refreshing}
        >
          <RefreshCw size={18} className={refreshing ? 'spinning' : ''} />
          {refreshing ? 'Refreshing...' : 'Refresh Data'}
        </button>

        <MetricsGrid metrics={data.metrics} summary={data.summary} />

        <PerformanceChart historical={data.historical} />

        <PositionsTable positions={data.summary.positions} />
      </div>
    </div>
  );
}

export default App;
