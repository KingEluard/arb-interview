"""
BTC-PERP Cross-Exchange Arbitrage Strategy

This algorithm monitors BTC-PERP prices on two exchanges and executes
arbitrage trades when price differences exceed a threshold.

Author: Trading Desk
Last Updated: 2024
"""

import pandas as pd
import numpy as np


def detect_arbitrage_opportunities(prices_a, prices_b, threshold=50):
    """
    Detect arbitrage opportunities between two exchanges.

    Args:
        prices_a: Series of prices from Exchange A
        prices_b: Series of prices from Exchange B
        threshold: Minimum spread required to trigger trade (default: $50)

    Returns:
        List of opportunities with format:
        [{'index': i, 'direction': str, 'spread': float}, ...]
    """
    # TODO: Consider real-world trading costs (transaction fees)
    # Hint: What if each trade costs money to execute?

    opportunities = []

    for i in range(len(prices_a)):
        price_a = prices_a.iloc[i]
        price_b = prices_b.iloc[i]

        # Calculate spread between exchanges
        spread_b_over_a = price_b - price_a  # B is expensive
        spread_a_over_b = price_a - price_b  # A is expensive

        # Check if spread exceeds threshold
        if spread_b_over_a > threshold:
            # Buy on A (cheap), Sell on B (expensive)
            opportunities.append({
                'index': i,
                'direction': 'buy_a_sell_b',
                'spread': spread_b_over_a
            })
        elif spread_a_over_b > threshold:
            # Buy on B (cheap), Sell on A (expensive)
            opportunities.append({
                'index': i,
                'direction': 'buy_b_sell_a',
                'spread': spread_a_over_b
            })

    return opportunities


def calculate_performance(opportunities, prices_a, prices_b):
    """
    Calculate performance metrics assuming all opportunities were traded.

    Args:
        opportunities: List of arbitrage opportunities
        prices_a: Series of prices from Exchange A
        prices_b: Series of prices from Exchange B

    Returns:
        Dictionary with performance metrics
    """
    total_trades = len(opportunities)

    if total_trades == 0:
        return {
            'total_trades': 0,
            'total_pnl': 0,
            'win_rate': 0,
            'avg_spread': 0
        }

    # Calculate P&L for each trade
    # Assumption: We capture the full spread as profit
    pnl_per_trade = [opp['spread'] for opp in opportunities]
    total_pnl = sum(pnl_per_trade)

    # Calculate win rate (trades with positive P&L)
    winning_trades = sum(1 for pnl in pnl_per_trade if pnl > 0)
    win_rate = (winning_trades / total_trades) * 100

    # Calculate average spread
    avg_spread = np.mean(pnl_per_trade)

    return {
        'total_trades': total_trades,
        'total_pnl': round(total_pnl, 2),
        'win_rate': round(win_rate, 2),
        'avg_spread': round(avg_spread, 2)
    }


if __name__ == "__main__":
    # Load test data
    print("Loading test price data...")
    df = pd.read_csv('test_prices.csv')

    print(f"Loaded {len(df)} price observations\n")

    # Extract price series
    prices_a = df['exchange_a_price']
    prices_b = df['exchange_b_price']

    # Detect arbitrage opportunities
    print("Detecting arbitrage opportunities (threshold = $50)...")
    opportunities = detect_arbitrage_opportunities(prices_a, prices_b, threshold=50)

    print(f"Found {len(opportunities)} opportunities\n")

    # Calculate performance
    print("Calculating performance metrics...")
    metrics = calculate_performance(opportunities, prices_a, prices_b)

    # Display results
    print("=" * 50)
    print("PERFORMANCE SUMMARY")
    print("=" * 50)
    print(f"Total Trades:    {metrics['total_trades']}")
    print(f"Total P&L:       ${metrics['total_pnl']:,.2f}")
    print(f"Win Rate:        {metrics['win_rate']:.1f}%")
    print(f"Avg Spread:      ${metrics['avg_spread']:.2f}")
    print("=" * 50)

    # Show sample opportunities
    if len(opportunities) > 0:
        print("\nSample Opportunities (first 5):")
        print("-" * 50)
        for i, opp in enumerate(opportunities[:5]):
            timestamp = df.iloc[opp['index']]['timestamp']
            print(f"{i+1}. {timestamp} | {opp['direction']} | Spread: ${opp['spread']:.2f}")
