from src.data.provider import DataProvider
from src.strategies.macro_strategy import InflationRegimeStrategy
from src.engine.backtester import BacktestEngine
def main():
    print("="*60)
    print("INITIALIZING MACRO-ECONOMIC STRATEGY ENGINE")
    print("="*60)
    
    # 1. Pipeline Data Ingestion
    data = DataProvider.generate_mock_market_data()
    
    # 2. Strategy Architecture Registration
    strategy = InflationRegimeStrategy(inflation_threshold=3.0)
    
    # 3. Running Simulation Framework
    engine = BacktestEngine(data=data, strategy=strategy, initial_capital=50000.0)
    metrics = engine.run()
    
    # 4. Reporting Core Financial Output KPIs
    for key, val in metrics.items():
        print(f"{key:<25}: {val}")
    print("="*60)

if __name__ == "__main__":
    main()