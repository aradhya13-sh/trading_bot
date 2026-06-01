# Trading Bot (CLI - Binance Futures Simulation)

## Overview
This is a Python-based CLI trading bot that simulates Binance Futures trading.  
It supports Market and Limit orders with BUY/SELL functionality.

---

## Features
- Market Order support
- Limit Order support
- BUY / SELL side support
- CLI based input system (argparse)
- Clean modular structure
- Logging system (trading.log)

---

## Project Structure

trading_bot/
 ├── bot/
 │    ├── client.py
 │    ├── orders.py
 │    ├── logging_config.py
 │
 ├── cli.py
 ├── requirements.txt
 ├── trading.log
 ├── README.md

---

## How to Run

### Install dependencies
pip install -r requirements.txt

---

### Run Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

---

### Run Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000

---

## Output Example

Market Order:
- orderId generated
- status: FILLED
- avgPrice returned

Limit Order:
- orderId generated
- status: NEW

---

## Logging
All logs are stored in trading.log file

It includes:
- Request logs
- Response logs
- Error logs

---

## Notes
This project runs in simulation mode.  
No real Binance API is required.

---

## Submission
This project is submitted as part of Python Developer Internship Task.