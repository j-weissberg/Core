import axios from 'axios';
import { DashboardData, PortfolioSummary, PortfolioMetrics } from './types';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const getDashboardData = async (
  accountId: string = '123456789',
  benchmark: string = 'SPY'
): Promise<DashboardData> => {
  const response = await api.get<DashboardData>('/api/dashboard', {
    params: { account_id: accountId, benchmark },
  });
  return response.data;
};

export const getPortfolio = async (
  accountId: string = '123456789'
): Promise<PortfolioSummary> => {
  const response = await api.get<PortfolioSummary>('/api/portfolio', {
    params: { account_id: accountId },
  });
  return response.data;
};

export const getMetrics = async (
  accountId: string = '123456789',
  benchmark: string = 'SPY'
): Promise<PortfolioMetrics> => {
  const response = await api.get<PortfolioMetrics>('/api/metrics', {
    params: { account_id: accountId, benchmark },
  });
  return response.data;
};

export default api;
