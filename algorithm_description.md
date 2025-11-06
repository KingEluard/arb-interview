# BTC-PERP Arbitrage Strategy Description

## Strategy Overview

This algorithm implements a **cross-exchange arbitrage strategy** for BTC-PERP (Bitcoin Perpetual Futures) contracts. It monitors prices on two cryptocurrency exchanges simultaneously and executes trades when price differences exceed a threshold.

---

## Core Logic

### Arbitrage Detection

The algorithm continuously monitors BTC-PERP prices on two exchanges:
- **Exchange A:** Primary exchange
- **Exchange B:** Secondary exchange

When a price differential exceeds the threshold, the algorithm executes opposing trades:

#### Scenario 1: Exchange B is more expensive
```
IF price_B - price_A > threshold:
    BUY on Exchange A (at lower price)
    SELL on Exchange B (at higher price)
    Profit = price_B - price_A
```

#### Scenario 2: Exchange A is more expensive
```
IF price_A - price_B > threshold:
    BUY on Exchange B (at lower price)
    SELL on Exchange A (at higher price)
    Profit = price_A - price_B
```

### Parameters

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| **Spread Threshold** | $50 | Minimum price difference to trigger trade |
| **Position Size** | $10,000 | Fixed amount per trade |
| **Execution Model** | Immediate | Assumes instant order fills |
| **Holding Period** | None | Positions closed immediately (round-trip) |

---

## Original Assumptions

When this strategy was designed (early 2023), the following assumptions were made:

### 1. Instant Execution
- Orders execute immediately at observed prices
- No latency between detection and execution
- No price slippage during order placement

### 2. Zero Transaction Costs
- No exchange fees considered in the model
- No network/gas fees
- No funding rate costs
- No withdrawal/deposit fees

**Note:** In reality, crypto exchanges charge trading fees:
- Typical maker/taker fees: 0.02% - 0.10% of trade value
- For a $10,000 position: ~$20-50 per trade side
- Round-trip (buy + sell): ~$40-100 total cost
- For this analysis, assume approximately **$25 per trade side** ($50 round-trip)

### 3. Unlimited Liquidity
- Any position size can be filled instantly
- No market impact from our orders
- Order books have sufficient depth at all price levels

### 4. Perfect Market Access
- Simultaneous access to both exchanges
- No downtime or connectivity issues
- Instant settlement of positions

---

## Historical Performance Context

### Early 2023: Strong Profitability
- ✅ Average spreads: **$115-120**
- ✅ Trade frequency: **50-60 trades/day**
- ✅ Daily P&L: **$180-200 profit**
- ✅ Win rate: **70-75%**

**Why it worked:** Large spreads provided cushion above any real-world costs

### Mid-2024 to Present: Declining Performance
- ⚠️ Average spreads: **$55-60**
- ⚠️ Trade frequency: **185-195 trades/day**
- ⚠️ Daily P&L: **-$70 to -$80 loss**
- ⚠️ Win rate: **30-35%**

**The Problem:** Despite spreads still occurring, strategy is now consistently losing money

---

## The Mystery

### What Changed?

The cryptocurrency arbitrage landscape evolved significantly:

1. **Market Efficiency Improved**
   - More arbitrage bots entered the market
   - Price discrepancies close faster
   - Spreads are smaller and shorter-lived

2. **Competition Increased**
   - Professional market makers deployed sophisticated systems
   - Latency became more critical
   - Small edges disappeared quickly

3. **Our Metrics Show:**
   - More trading opportunities detected (spread > $50)
   - Higher trade frequency
   - Yet profitability turned negative

### Current Symptoms

From `performance.csv`, we observe:
- 📈 Number of trades **increasing** (~55 → ~190/day)
- 📉 Average spread size **decreasing** ($118 → $57)
- 📉 P&L **turned negative** (+$188 → -$75/day)
- 📉 Win rate **declining** (72% → 32%)
- 📈 Execution latency **increasing** (23ms → 83ms)

---

## Your Challenge

### Question to Answer:
**Why is a strategy that trades more frequently with spreads still above threshold now losing money?**

### What to Investigate:
1. Are the original assumptions still valid?
2. What real-world costs were overlooked?
3. How do smaller spreads interact with hidden costs?
4. Why does higher trade frequency correlate with losses?

### Expected Deliverable:
- Root cause diagnosis
- Data-driven analysis
- Proposed solution to restore profitability

---

## Algorithm Implementation

The current implementation can be found in `strategy.py`. Key functions:

```python
detect_arbitrage_opportunities(prices_a, prices_b, threshold=50)
    → Returns list of trading opportunities

calculate_performance(opportunities, prices_a, prices_b)
    → Calculates P&L and performance metrics
```

---

## Data Files

### performance.csv
Historical daily metrics from Jan 2023 - Dec 2024 (~730 days):
- Trade counts per day
- Average spreads
- Gross P&L per day
- Win rates
- Execution latency
- Note: Dataset includes realistic noise with ~3% missing values

### test_prices.csv
One day of minute-level data (1440 data points):
- Timestamps
- Exchange A prices
- Exchange B prices
- Volume data for both exchanges

### performance_analysis.png
A sample analysis chart showing:
- Weekly P&L trends over time
- Trade frequency patterns
- Average spread evolution
- Execution latency changes

**Use this as reference** to guide your own analysis. You can create similar visualizations or different ones that help tell the story of declining performance.

---

## Important Notes

⚠️ **This is a simplified simulation for educational purposes.**

Real arbitrage strategies must account for:
- Exchange fees (maker/taker fees typically 0.02%-0.10%)
- Network latency and execution delays
- Slippage (price movement during execution)
- Funding rates (for perpetual contracts)
- Withdrawal limits and settlement times
- Counterparty and operational risks
- Regulatory compliance

**The goal of this exercise is to identify a fundamental oversight in the strategy that's causing losses, not to build a production-ready trading system.**

---

## Success Criteria

You've successfully analyzed this strategy if you can:
1. ✅ Identify the specific factor causing losses
2. ✅ Explain why it wasn't a problem in 2023 but is now
3. ✅ Propose a practical fix
4. ✅ Support your analysis with data

---

## 💡 Hints for Getting Started

If you're not sure where to begin:

1. **Start with the data:** Open `performance.csv` and look at how metrics changed over time
2. **Look for the paradox:** We're trading MORE but losing MORE money. Why?
3. **Question the assumptions:** Review the "Original Assumptions" section above - which assumptions might not hold in reality?
4. **Think about real costs:** What does it cost to execute trades on an exchange in the real world?
5. **Do the math:** If a spread is $60 and fees are $50, how much profit is left?

Remember: The answer is simpler than you might think. Focus on the fundamentals!

Good luck! 📊
