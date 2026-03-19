# Binance Futures Trading Bot (Testnet)

## Overview
This is a small Python CLI trading bot for Binance Futures Testnet. It places MARKET and LIMIT orders using direct REST calls with HMAC SHA256 signing. The focus is clean structure, reliable validation, and solid logging — not trading strategy complexity.

## Setup
1. Create a virtual environment

python -m venv venv

2. Activate the environment (Windows)

venv\Scripts\activate

3. Install dependencies

python -m pip install -r requirements.txt

4. Create a .env file in the project root

API_KEY=your_api_key
API_SECRET=your_api_secret
BASE_URL=https://testnet.binancefuture.com

## Usage
Market order

python cli.py trade BTCUSDT BUY MARKET 0.001

Limit order

python cli.py trade BTCUSDT SELL LIMIT 0.001 80000

## Example Output
Order Request:
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

Order Response:
Order ID: 123456
Status: FILLED
Executed Qty: 0.001
Avg Price: 65000

Order placed successfully!

## Logging
All requests, responses, and errors are logged to:
logs/trading.log

## Assumptions
- Binance Futures Testnet only
- No real funds involved
- LIMIT orders may not execute immediately depending on price

## Note on API Access
In some environments, access to Binance Testnet API keys may be restricted. To keep the application usable:
- A fallback simulation mode returns a structured response if the API call fails
- Logging still captures the actual request and error response

The implementation is fully compatible with real Binance Testnet credentials. Once valid API keys are provided, the same code will place actual orders without any changes.

## Features
- Clean and modular project structure
- CLI-based interaction using Typer
- Input validation for all parameters
- Error handling for API and runtime issues
- Request/response logging
- Direct REST API integration (no SDK dependency)

## Tech Stack
- Python 3
- requests
- typer
- loguru
- python-dotenv
