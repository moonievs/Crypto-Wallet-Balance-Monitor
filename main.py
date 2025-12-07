import time
import logging
from typing import Dict, Any

import utils
import config

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def _get_initial_transactions():
    transactions = utils.get_recent_transactions()
    if len(transactions["result"]) == 0:
        logging.warning("get_recent_transactions returned no transactions, address may not contain any transactions or invalid.")
        return None

    most_recent = transactions["result"][0]
    return most_recent

def _extract_tx_info(tx: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalize and parse transaction info into a structured dict.
    """
    return {
        "hash": tx["hash"],
        "timestamp": int(tx["timeStamp"]),
    }

def run_monitor():
    initial_tx = _get_initial_transactions()
    if initial_tx is None:
        logging.warning("No initial transactions found, setting sensible defaults.")
        last_seen_hash = None
        last_seen_timestamp = 0
    else:
        tx_info = _extract_tx_info(initial_tx)
        last_seen_hash= tx_info["hash"]
        last_seen_timestamp = tx_info["timestamp"]
        logging.info(f"Starting monitor from transaction {last_seen_hash} at timestamp {last_seen_timestamp}")
    
    while True:
        new_transactions = []
        try:
            transactions = utils.get_recent_transactions()
            if len(transactions["result"]) == 0:
                logging.warning("get_recent_transactions returned no transactions, skipping this poll.")
                time.sleep(config.POLL_INTERVAL_SECONDS)
                continue
            else:
                latest_new_tx = _extract_tx_info(transactions["result"][0])
                latest_new_hash = latest_new_tx["hash"]
                latest_new_timestamp = latest_new_tx["timestamp"]

            for tx in transactions["result"]:
                tx_info = _extract_tx_info(tx)
                tx_timestamp = tx_info["timestamp"]
                tx_hash = tx_info["hash"]

                if tx_timestamp > last_seen_timestamp or (tx_timestamp == last_seen_timestamp and tx_hash != last_seen_hash):
                    logging.info(f"New transaction detected: {tx_hash} at {tx_timestamp}")
                    new_transactions.append(tx)
                else:
                    break

            if new_transactions:
                last_seen_timestamp = latest_new_timestamp
                last_seen_hash = latest_new_hash
                utils.send_transaction(list(reversed(new_transactions)))
            else:
                logging.info("No new transactions found.")

            time.sleep(config.POLL_INTERVAL_SECONDS)
        
        except Exception as e:
            logging.error(f"Error occurred during monitoring: {e}")
            time.sleep(config.POLL_INTERVAL_SECONDS)

if __name__ == "__main__":
    run_monitor()
