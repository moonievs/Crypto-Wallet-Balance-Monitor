import config
import requests
from web3 import Web3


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
            except Exception as e:
                print(e)
        else:
            raise Exception("Requests returned unaccepted response", json_response["message"])
    else:
        raise Exception(f"Failed to get Status 200 when fetching '{params["address"]}' wallet information.")

    return eth_balance

def get_coin_price(slug:str) -> str:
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

