# Binance Futures Testnet Trading Bot

## Overview

This project is a simple command-line trading bot built using Python and the Binance Futures Testnet API.

The bot allows users to place both MARKET and LIMIT orders on Binance USDT-M Futures Testnet. It supports BUY and SELL orders, validates user inputs, logs API activity, and handles common errors gracefully.

The project was developed as part of a Python Developer application task.

---

## Features

* Place MARKET orders
* Place LIMIT orders
* Support for BUY and SELL sides
* Command-line interface using argparse
* Input validation
* Logging of requests, responses, and errors
* Exception handling for invalid inputs and API failures
* Uses Binance Futures Testnet (no real funds involved)

---

## Project Structure

```text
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
├── requirements.txt
├── README.md
└── .env
```

---

## Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd trading_bot
```

### 2. Create and activate a virtual environment

Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Binance Testnet Configuration

Create a `.env` file in the project root:

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

The API credentials should be generated from the Binance Futures Testnet account.

---

## Running the Bot

### MARKET Order Example

```bash
python cli.py \
--symbol BTCUSDT \
--side BUY \
--type MARKET \
--quantity 0.001
```

Example Output:

```text
ORDER REQUEST
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}

SUCCESS
Order ID: 13806704926
Status: NEW
Executed Qty: 0.0000
Avg Price: 0.00
```

---

### LIMIT Order Example

```bash
python cli.py \
--symbol BTCUSDT \
--side SELL \
--type LIMIT \
--quantity 0.001 \
--price 100000
```

Example Output:

```text
ORDER REQUEST
{'symbol': 'BTCUSDT', 'side': 'SELL', 'type': 'LIMIT', 'quantity': 0.001, 'price': 100000}

SUCCESS
Order ID: 13806759382
Status: NEW
Executed Qty: 0.0000
Avg Price: 0.00
```

---

## Validation

The application validates:

* Order side (BUY / SELL)
* Order type (MARKET / LIMIT)
* Quantity must be greater than zero
* LIMIT orders require a price

If validation fails, an appropriate error message is displayed.

---

## Logging

All API requests, responses, and errors are logged to:

```text
logs/trading.log
```

Example log entry:

```text
2026-06-02 17:15:23 - INFO - REQUEST: {...}
2026-06-02 17:15:24 - INFO - RESPONSE: {...}
```

---

## Error Handling

The application handles:

* Invalid order side
* Invalid order type
* Invalid quantity values
* Missing limit order price
* Binance API errors
* Network-related exceptions

---

## Assumptions

* The user has a valid Binance Futures Testnet account.
* API credentials are stored in a `.env` file.
* The provided symbol exists on Binance Futures Testnet.
* Internet access is available while placing orders.

---

## Notes

This project uses Binance Futures Testnet for testing purposes only. No real funds are used and all orders are placed in the simulated trading environment.
