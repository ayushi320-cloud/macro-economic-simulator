from abc import ABC, abstractmethod
import pandas as pd

class BaseStrategy(ABC):
    """
    Abstract Base Class for all trading strategies.
    Ensures scalability and enforces strict architectural structure.
    """
    @abstractmethod
    def generate_signal(self, current_date: pd.Timestamp, historical_data: pd.DataFrame) -> int:
        """
        Processes past/current data up to current_date to generate an execution signal.
        Returns: 1 (Buy/Hold), -1 (Short/Cash Out), 0 (No Action)
        """
        pass