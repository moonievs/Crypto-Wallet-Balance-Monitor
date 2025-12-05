import utils
import requests



if __name__ == "__main__":
    try:
        wallet_bal = float(utils.get_wallet_balance())
        price = float(utils.get_coin_price("ethereum"))
    except:
        print(Exception)

    usd_balance = f"${(wallet_bal*price):,.2f}"
    print(usd_balance)
