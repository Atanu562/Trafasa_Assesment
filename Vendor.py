import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

mock_db = {
    "V001": {"name": "Alpha Corp", "rating": 4.5},
    "V002": {"name": "Beta Ltd", "rating": 3.8},
    "V004": {"name": "Delta Inc", "rating": 4.9},
}

def fetch_vendor_data(vendor_ids):
    result = {}

    for vendor_id in vendor_ids:
        time.sleep(0.5)

        try:
            if vendor_id in mock_db:
                result[vendor_id] = mock_db[vendor_id]
                logging.info(f"Vendor {vendor_id} fetched successfully.")
            else:
                logging.warning(f"Vendor ID {vendor_id} not found.")
        except Exception as e:
            logging.error(f"Error fetching {vendor_id}: {e}")

    return result

if __name__ == "__main__":
    vendor_list = ["V001", "V002", "V003", "V004"]
    data = fetch_vendor_data(vendor_list)
    print("\nRetrieved Vendor Data:")
    print(data)