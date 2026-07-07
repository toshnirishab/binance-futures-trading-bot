# Binance Futures Testnet Trading Bot

## Overview

This project is a Python command-line trading bot developed for the Binance USDT-M Futures Testnet. It allows users to place MARKET and LIMIT orders using Binance's API while following a clean and modular project structure. The application includes input validation, logging, and exception handling to ensure reliable and maintainable code.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL orders
- Command-line interface using argparse
- Input validation
- Logging of API requests, responses, and errors
- Exception handling for API and network errors
- Modular and reusable code structure

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── test_client.py
├── test_logger.py
├── test_orders.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Requirements

- Python 3.9 or higher
- Binance Futures Testnet account
- Binance Futures Testnet API Key and Secret
- Internet connection

---

## Installation

### Clone the repository

```bash
git clone https://github.com/toshnirishab/trading_bot.git

cd trading_bot
```

### Create a virtual environment

**Mac/Linux**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

**Windows**

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure API Credentials

Create a `.env` file in the project directory.

```
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
```

Do not upload your `.env` file to GitHub.

---

## Running the Application

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000
```

---

## Example Output

```
========== ORDER SUMMARY ==========
Symbol     : BTCUSDT
Side       : BUY
Type       : MARKET
Quantity   : 0.001
===================================

✅ Order placed successfully!

Order ID       : 19781436179
Status         : NEW
Executed Qty   : 0.0000
Average Price  : None
```

---

## Logging

All API requests, responses, and application errors are automatically recorded in:

```
logs/trading.log
```

Example:

```
2026-07-07 12:30:45 | INFO | MARKET ORDER | Symbol=BTCUSDT | Side=BUY | Quantity=0.001

2026-07-07 12:30:46 | INFO | Response: {...}
```

---

## Error Handling

The application handles the following scenarios:

- Invalid symbol
- Invalid order type
- Invalid quantity
- Invalid price
- Missing API credentials
- Binance API errors
- Network failures
- Unexpected runtime exceptions

---

## Technologies Used

- Python 3
- python-binance
- python-dotenv
- argparse
- logging

---

## Assumptions

- The user has a valid Binance Futures Testnet account.
- API credentials are valid and stored in the `.env` file.
- The trading symbol exists on Binance Futures Testnet.
- The user has sufficient testnet balance.
- The system has an active internet connection.

---

## Future Improvements

- Stop-Limit Orders
- OCO Orders
- Interactive CLI Menu
- Streamlit Web Interface
- Order History
- Position Monitoring
- Portfolio Dashboard

---

## Author

**Rishab Toshniwal**

GitHub: https://github.com/toshnirishab

LinkedIn: https://www.linkedin.com/in/rishab-toshniwal-470a0b193/

---

## License

This project was developed for educational purposes and as part of a technical assessment.