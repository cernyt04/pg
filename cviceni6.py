import requests


def download_rates(url):
    response = requests.get(url)
    response.raise_for_status()  # Raise an error for bad responses
    return response.json()

if __name__ == "__main__":
    url = "https://www.cnb.cz/cs/financni_trhy/devizovy_trh/kurzy_devizoveho_trhu/denni_kurz.text"
    rates = download_rates(url)
    print(rates)    # Example usage: print the exchange rates
    for currency, rate in rates['rates'].items():
        print(f"1 USD = {rate} {currency}")