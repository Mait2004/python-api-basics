# Python API Basics

A simple project to fetch live data from real-world APIs (Weather and Crypto) using Python.

## Features
- Fetch Bitcoin price and market data
- Fetch top 5 cryptocurrencies
- Fetch weather data by city

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/python-api-basics.git
cd python-api-basics
```

2. Install dependencies:
```bash
pip install requests
```

## Scripts

### fetch_crypto.py
Fetches Bitcoin data from Coinpaprika API
```bash
python fetch_crypto.py
```

### fetch_top_cryptos.py
Fetches top 5 cryptocurrencies
```bash
python fetch_top_cryptos.py
```

### fetch_weather.py
Fetches weather data (uses Open-Meteo API, no API key needed)
```bash
python fetch_weather.py
```

## APIs Used
- Coinpaprika: https://api.coinpaprika.com/
- Open-Meteo: https://api.open-meteo.com/

## Requirements
- Python 3.6+
- requests library
