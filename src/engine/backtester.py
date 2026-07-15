import numpy as np
import pandas as pd
from src.strategies.base import BaseStrategy

class BacktestEngine:
    """
    A sequential backtesting engine that simulates capital allocation,
    enforces execution safety rules, and reports system risk profiles.
    """
    def __init__(self, data: pd.DataFrame, strategy: BaseStrategy, initial_capital: float = 100000.0):
        self.data = data.sort_index()
        self.strategy = strategy
        self.initial_capital = initial_capital
        
    def run(self) -> dict:
        capital = self.initial_capital
        position = 0.0
        equity_curve = []
        
        # Chronological day-by-day simulation loop
        for current_date in self.data.index:
            current_price = self.data.loc[current_date, 'price']
            
            # Request action from structural strategy block
            signal = self.strategy.generate_signal(current_date, self.data)
            
            # Simple trade execution math
            if signal == 1 and capital > 0:  # Go Long
                position = capital / current_price
                capital = 0.0
            elif signal == -1 and position > 0:  # Liquidation/Cash Out
                capital = position * current_price
                position = 0.0
                
            # Track dynamic total account value
            current_value = capital + (position * current_price)
            equity_curve.append(current_value)
            
        results_df = pd.DataFrame(index=self.data.index)
        results_df['portfolio_value'] = equity_curve
        results_df['returns'] = results_df['portfolio_value'].pct_change().fillna(0)
        
        return self._calculate_metrics(results_df)

    def _calculate_metrics(self, results: pd.DataFrame) -> dict:
        total_return = (results['portfolio_value'].iloc[-1] / self.initial_capital) - 1
        
        # Sharpe Ratio math (Assuming daily risk free rate ~ 0%)
        std_dev = results['returns'].std()
        sharpe = (results['returns'].mean() / std_dev * np.sqrt(252)) if std_dev != 0 else 0
        
        # Max Drawdown calculation 
        rolling_max = results['portfolio_value'].cummax()
        drawdowns = (results['portfolio_value'] - rolling_max) / rolling_max
        max_drawdown = drawdowns.min()
        
        return {
            "Total Return (%)": round(total_return * 100, 2),
            "Sharpe Ratio": round(sharpe, 2),
            "Max Drawdown (%)": round(max_drawdown * 100, 2),
            "Final Value ($)": round(results['portfolio_value'].iloc[-1], 2)
        }