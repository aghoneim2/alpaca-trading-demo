import requests

# account from sandbox to work with
accountId = ""

# url to complete account from sandbox
url = "https://broker-api.sandbox.alpaca.markets/v1/trading/accounts/{accountId}/orders"

# stock to buy
stock = "APPL"
# qty of shares
qty = 1
# orderType
orderType = "buy"

# security key
apiHash = ""

payload = {
    "type": "market",
    "time_in_force": "day",
    "commission_type": "notional",
    "symbol": stock,
    "qty": qty,
    "side": orderType
}
headers = {
    "accept": "application/json",
    "content-type": "application/json",
    "authorization": "Basic {apiHash}"
}

response = requests.post(url, json=payload, headers=headers)

print(response.text)
