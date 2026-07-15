import pandas as pd
from src.strategies.base import BaseStrategy

class InflationRegimeStrategy(BaseStrategy):
    """
    A quantitative macro strategy that dynamic shifts capital allocation
    based on consumer price index (CPI) changes.
    """
    def __init__(self, inflation_threshold: float = 3.5):
        self.inflation_threshold = inflation_threshold

    def generate_signal(self, current_date: pd.Timestamp, historical_data: pd.DataFrame) -> int:
        # Prevent Look-Ahead Bias: Only analyze rows on or before the current step
        available_data = historical_data.loc[historical_data.index <= current_date]
        
        if available_data.empty:
            return 0
            
        current_inflation = available_data['inflation'].iloc[-1]
        
        # Strategy rule: Risk-off if inflation is above target threshold
        if current_inflation > self.inflation_threshold:
            return -1  # Sell/De-risk
        else:
            return 1   # Buy/Stay Long