# Binance Futures Testnet Trading Bot

## Features
- Place MARKET orders
- Place LIMIT orders
- Input validation
- Logging system
- Binance Futures Testnet integration
- CLI interface using argparse

## Setup

1. Clone repository
2. Create virtual environment
3. Install dependencies:
   pip install -r requirements.txt
4. Create .env file:
   BINANCE_API_KEY=your_key
   BINANCE_API_SECRET=your_secret

## Run

Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 64000

## Logging
All logs are stored in:
trading_bot.log