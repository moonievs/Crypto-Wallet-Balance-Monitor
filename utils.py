import requests
from web3 import Web3
import datetime
from datetime import timezone

import config

def get_wallet_balance():
    params = {
        "apikey": config.ETHERSCAN_API,
        "chainid": "1",
        "module": "account",
        "action": "balance",
        "address": config.ADDRESS_QUERY
    }
    
    r = requests.get(url=config.ETHERSCAN_URL, params=params, timeout=30)

    if r.status_code == 200:
        json_response = r.json()
        
        if json_response["message"] == "OK":
            wei_balance = json_response["result"]
            try:
                eth_balance = Web3.from_wei(int(wei_balance), 'ether')
                return eth_balance
            except Exception as e:
                print(e)
                return None
        else:
            raise Exception("Requests returned unaccepted response", json_response["message"])
    else:
        raise Exception(f"Failed to get Status 200 when fetching {params['address']} wallet information.")


def get_recent_transactions():
    params = {
        "apikey": config.ETHERSCAN_API,
        "chainid": "1",
        "module": "account",
        "action": "txlist",
        "address": config.ADDRESS_QUERY,
        "sort": "desc"
    }
    
    r = requests.get(url=config.ETHERSCAN_URL, params=params, timeout=30)

    if r.status_code == 200:
        json_response = r.json()
        return json_response
    else:
        raise Exception(f"Failed to get 200 status, got {r.status_code} instead.")

def send_transaction(transactions):
    for transaction in transactions:
        transaction_hash = transaction["hash"]
        amount = transaction["value"]
        timestamp = int(transaction["timeStamp"])
        sent_to = transaction["to"]
        sent_from = transaction["from"]

        eth_amount = Web3.from_wei(int(amount), "ether")
        tx_time = datetime.datetime.fromtimestamp(timestamp, timezone.utc)

        if sent_from.lower() == config.ADDRESS_QUERY.lower():
            color = 15548997
        elif sent_to.lower() == config.ADDRESS_QUERY.lower():
            color = 5763719
        
        if sent_from.lower() == config.ADDRESS_QUERY.lower():
            sent_from = "My Wallet"
        if sent_to.lower() == config.ADDRESS_QUERY.lower():
            sent_to = "My Wallet"

        embed = {
            "title": "🔔 New Transaction Detected",
            "color": color,
            "fields": [
                {
                    "name": "📄 Transaction Hash",
                    "value": f"`{transaction_hash}`",
                    "inline": False
                },
                {
                    "name": "📤 From",
                    "value": f"`{sent_from}`",
                    "inline": True
                },
                {
                    "name": "📥 To",
                    "value": f"`{sent_to}`",
                    "inline": True
                },
                {
                    "name": "⏱ Time",
                    "value": f"`{datetime.datetime.strftime(tx_time, '%d/%m/%Y at %H:%M:%S')}`",
                    "inline": False
                },
                {
                    "name": "💰 Amount",
                    "value": f"`{eth_amount:.6f} ETH`",
                    "inline": False
                }
            ],
            "footer": {"text": "New Transaction Found"},
            "timestamp": datetime.datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        }

        data = {
            "content": "@everyone",
            "embeds": [embed]
        }

        response = requests.post(config.WEBHOOK_URL, json=data, timeout=30)

        if response.status_code >= 400:
            print(f"Failed to send to Discord webhook: {response.text}")

def get_coin_price(slug: str):
    #make the request, get the json
    params = {
        "slug":slug
        }
    
    r = requests.get(url=config.CMC_URL, headers=config.CMC_HEADERS, params=params, timeout=30)
    
    if r.status_code == 200: # check for positive status
        crypto_data = r.json()

        if crypto_data["status"]["error_code"] == 0:
             
            if not crypto_data["data"]:
                raise Exception(f"There are no valid keys in the data json, likely because {slug} information does not exist.")
            # if success, set price value using json response
            else:
                coin_id = list(crypto_data["data"].keys())[0]
                data_location = crypto_data["data"][coin_id]["quote"]["USD"]

                price = data_location["price"]
        
        else:    # check reponse status (CMC response contains own status & errors)
            raise Exception(f"Fetch for {slug} failed: {crypto_data['status']['error_message']}") #raise CMC error message

    else:
        raise Exception(f"Failed to get Status 200, instead got {r.status_code} because of ")

    return price

