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

ADDRESS_QUERY = "0xa0be6fab6b0a61a5abab1efbc2af80a00befc971"
