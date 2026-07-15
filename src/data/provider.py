import numpy as np
import pandas as pd

class DataProvider:
    """
    Simulates production-grade financial and economic time-series data.
    Ensures zero external API failure modes during live repository review.
    """
    @staticmethod
    def generate_mock_market_data(days: int = 252 * 5) -> pd.DataFrame:
        np.random.seed(42)  # For reproducible unit testing
        date_range = pd.date_range(end=pd.Timestamp.now(), periods=days, freq='D')
        
        # Simulate Index price via geometric brownian motion
        returns = np.random.normal(0.0003, 0.012, days)
        price = 100 * np.exp(np.cumsum(returns))
        
        # Simulate a multi-year macroeconomic inflation cycle
        time_index = np.linspace(0, 10, days)
        inflation = 2.0 + 2.5 * np.sin(time_index) + np.random.normal(0, 0.2, days)
        
        df = pd.DataFrame({'price': price, 'inflation': inflation}, index=date_range)
        df.index.name = 'date'
        return df