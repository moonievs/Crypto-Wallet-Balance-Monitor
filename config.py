import os
from dotenv import load_dotenv

load_dotenv()

ETHERSCAN_URL = "https://api.etherscan.io/v2/api"
ETHERSCAN_API = os.getenv("ETHERSCAN_API")

CMC_URL = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/quotes/latest"
CMC_API = os.getenv("CMC_API")
CMC_HEADERS = {
  'Accepts': 'application/json',
  'X-CMC_PRO_API_KEY': CMC_API,
}

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK")

POLL_INTERVAL_SECONDS = 5

ADDRESS_QUERY = os.getenv("ADDRESS")
