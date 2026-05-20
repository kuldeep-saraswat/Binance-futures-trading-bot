# Binance Futures Testnet Trading Bot

A simple Python CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- Input validation
- Logging of requests and responses
- Exception handling
- Clean modular structure

## Project Structure

trading_bot/
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
├── cli.py
├── requirements.txt
└── README.md

## Setup

### 1. Clone Repository
```bash
git clone <your_repo_url>
cd trading_bot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Create .env file
```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

### 4. Run Examples

MARKET Order:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

LIMIT Order:
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

## Assumptions
- Binance Futures Testnet account is active
- API credentials are valid
- User has sufficient balance in testnet wallet

## Logs
Logs are stored inside:
```bash
logs/trading_bot.log
```
