import requests

def get_bitcoin_data():
    """Fetch Bitcoin data from Coinpaprika API"""
    url = "https://api.coinpaprika.com/v1/tickers/btc-bitcoin"
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise error for bad status
        
        data = response.json()
        
        print("Bitcoin Data:")
        print(f"Name: {data['name']}")
        print(f"Symbol: {data['symbol']}")
        print(f"Rank: {data['rank']}")
        print(f"Price (USD): ${data['quotes']['USD']['price']:.2f}")
        print(f"Market Cap (USD): ${data['quotes']['USD']['market_cap']:,.0f}")
        print(f"24h Change: {data['quotes']['USD']['percent_change_24h']:.2f}%")
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")

if __name__ == "__main__":
    get_bitcoin_data()
