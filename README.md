# BTC-PERP Arbitrage Strategy Interview Activity

## Overview

This is a **30-minute technical interview activity** designed for Data Analyst and Quant Developer candidates. The activity tests analytical thinking, data analysis skills, and practical coding ability in a realistic trading scenario.

**Duration:** 30 minutes total
- Part 1 (15 min): Data analysis and problem diagnosis
- Part 2 (15 min): Live coding to fix the issue

**Skill Level:** Junior to Mid-level algorithm developers with Python experience

**Important Notes:**
- Interviewer will provide guidance and hints as needed throughout the activity
- **You may use any AI agents** (ChatGPT, Claude, Copilot, etc.) to assist you during this activity
- Using AI tools is encouraged - we want to see how you work in a realistic development environment

---

## Background: Cryptocurrency Arbitrage

### What is BTC-PERP?
BTC-PERP (Bitcoin Perpetual Futures) is a derivative contract that tracks Bitcoin's price without an expiration date. Different exchanges can have slightly different prices for the same contract due to:
- Supply/demand imbalances
- Geographic differences
- Exchange-specific features
- Temporary liquidity issues

### Arbitrage Strategy
Arbitrage exploits these price differences by simultaneously buying on the cheaper exchange and selling on the expensive exchange, capturing the spread as profit. In theory, this is "risk-free" profit since positions are hedged.

### Real-World Complexity
This activity uses a **simplified simulation**. Real arbitrage trading involves:
- Exchange fees and funding rates
- Network latency and execution delays
- Slippage (price movement during execution)
- Position limits and margin requirements
- Withdrawal/deposit times and fees
- Regulatory considerations

---

## Part 1: Analysis Task (15 minutes)

### Your Mission
You're a quantitative analyst reviewing a BTC-PERP arbitrage strategy that's losing money. The algorithm was profitable in early 2023 but has been declining throughout 2024. Your job is to **diagnose why the strategy is failing**.

### Files Provided
- `algorithm_description.md` - Strategy logic and assumptions
- `performance.csv` - ~730 days (2 years) of daily performance metrics with some missing data
- `test_prices.csv` - One day of minute-level price data from two exchanges
- `strategy.py` - Current algorithm implementation
- `performance_analysis.png` - **Reference chart** to inspire your own analysis and visualizations

### Tasks
1. **Analyze the data** in `performance.csv` to identify trends
2. **Review the algorithm** in `strategy.py` to understand the logic
3. **Identify the root cause** of declining profitability
4. **Propose a solution** to fix the strategy

### Deliverables
- **Data analysis:** Create your own analysis of the performance data
  - Use `performance_analysis.png` as a **reference/inspiration** for what good analysis looks like
  - You can recreate similar charts or create different visualizations that tell the story
  - Support your conclusions with data/charts
- **Verbal explanation** of your findings (2-3 minutes)
- **Specific hypothesis** about what's causing losses
- **Proposed fix** approach

### Tips
- Focus on the data first - what patterns do you see?
- Look for correlations between metrics
- Consider what changed between 2023 and 2024
- Think about real-world trading costs
- **Feel free to use AI tools** (ChatGPT, Claude, etc.) to help analyze data or brainstorm ideas

---

## Part 2: Coding Task (15 minutes)

### Your Mission
Implement your proposed fix to the algorithm in `strategy.py`. The goal is to improve profitability while maintaining the core arbitrage logic.

### Tasks
1. **Modify `strategy.py`** to implement your fix
2. **Test your changes** using the provided data
3. **Demonstrate improvement** with before/after metrics
4. **Explain your code** briefly

### Deliverables
- Working Python code (runs without errors)
- Improved performance metrics
- Brief explanation of your changes

### Constraints
- Keep the code simple and readable
- Use only pandas, numpy, matplotlib (no external libraries)
- Focus on getting working code first, then optimize
- Add comments to explain your logic
- **You may use AI coding assistants** (Copilot, ChatGPT, Claude, etc.) to help write and debug code

---

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Basic Python libraries

### Installation
```bash
# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install pandas numpy matplotlib
```

### Running the Code
```bash
# Run the current algorithm
python strategy.py

# After making your changes in Part 2
python strategy.py  # to see the improvement
```

### Verify Setup
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load test data
df = pd.read_csv('test_prices.csv')
print(df.head())
print("Setup successful!")
```

---

## File Descriptions

| File | Purpose | Size |
|------|---------|------|
| `README.md` | This file - activity overview | - |
| `algorithm_description.md` | Strategy explanation | 1 page |
| `strategy.py` | Current algorithm implementation | ~115 lines |
| `performance.csv` | Daily performance data (2 years) | 731 rows |
| `test_prices.csv` | Minute-level price data (1 day) | 1440 rows |
| `performance_analysis.png` | Reference chart - Create your own inspired by this | Image |

---

## Important Notes

### This is a Simplified Simulation
Real crypto arbitrage is significantly more complex:
- ⚠️ Execution is not instant (latency matters)
- ⚠️ Prices move during order execution (slippage)
- ⚠️ Liquidity varies (large orders move markets)
- ⚠️ Multiple fee types (maker/taker, withdrawal, funding)
- ⚠️ Regulatory and operational risks

### Learning Focus
This activity is designed to test:
1. **Analytical thinking:** Can you diagnose problems using data?
2. **Domain knowledge:** Do you consider real-world trading factors?
3. **Coding skills:** Can you implement solutions cleanly?
4. **Communication:** Can you explain findings clearly?
5. **Pragmatism:** Do you seek simple solutions first?

---

## Success Criteria

You'll successfully complete this activity when you:
1. ✅ Identify the root cause of declining profitability
2. ✅ Implement a working solution in code
3. ✅ Demonstrate measurable improvement in metrics
4. ✅ Explain your reasoning clearly

---

## Questions or Issues?

**Technical issues:**
- Ensure Python 3.8+ is installed
- Verify all CSV files are in the same directory
- Check pandas, numpy, matplotlib are installed
- Ask your interviewer if you encounter problems

**During the activity:**
- Feel free to ask clarifying questions
- Don't hesitate to think out loud
- Use any resources or AI tools you normally would

---

**Good luck! 🚀**
