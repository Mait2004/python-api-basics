import requests

def get_crypto_list():
    """Fetch top 5 cryptocurrencies"""
    url = "https://api.coinpaprika.com/v1/tickers"
    
    try:
        response = requests.get(url, params={'limit': 5})
        response.raise_for_status()
        
        data = response.json()
        
        print("Top 5 Cryptocurrencies:")
        print("-" * 60)
        
        for coin in data:
            print(f"\n{coin['rank']}. {coin['name']} ({coin['symbol']})")
            print(f"   Price: ${coin['quotes']['USD']['price']:.2f}")
            print(f"   Market Cap: ${coin['quotes']['USD']['market_cap']:,.0f}")
            
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")

if __name__ == "__main__":
    get_crypto_list()
