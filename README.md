# Macro-Economic Strategy Simulator

A high-performance, object-oriented backtesting engine designed to evaluate investment strategy performance across fluctuating macroeconomic regimes.

## 📌 Project Overview
The Macro-Economic Strategy Simulator is a Python-based quantitative backtesting framework. It provides a modular environment to simulate how different investment strategies perform under various market conditions. Designed with strict software engineering principles, the engine eliminates look-ahead bias and ensures reproducible risk metrics.

## 🏗️ Architectural Core Highlights
*   **Strategy Pattern:** Employs an extensible architecture where new strategies can be plugged into the engine without modifying the core execution logic.
*   **Time-Series Integrity:** Built with rigorous timeline boundaries; data providers are queried in a way that prevents "future leakage" (look-ahead bias) during backtesting.
*   **Vectorized Analytics:** Utilizes `numpy` and `pandas` to deliver high-speed computation of key performance indicators (KPIs).
*   **Risk Metrics:** Automatically computes:
    *   **Annualized Sharpe Ratio** (Risk-adjusted return profile)
    *   **Max Drawdown** (Maximum peak-to-trough decline)
    *   **Cumulative Returns** (Total performance over the simulation period)

## 🛠️ Tech Stack
*   **Language:** Python 3.x
*   **Core Libraries:** `pandas`, `numpy`
*   **Testing:** `pytest`
*   **Environment:** Virtual environment support

## 🚀 Quick Execution

### 1. Prerequisites
Ensure you have Python installed. Clone the repository and navigate into the project folder:

```bash
git clone [https://github.com/ayushi320-cloud/macro-economic-simulator.git](https://github.com/ayushi320-cloud/macro-economic-simulator.git)
cd macro-economic-simulator