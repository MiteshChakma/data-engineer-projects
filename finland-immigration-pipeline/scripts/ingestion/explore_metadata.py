import requests
# phase 1: 
# The base of the API tree
API_URL = "https://kototietokanta.stat.fi/PXWeb/api/v1/en/Kototietokanta/tyokay/kansal/paa/"

def check_Connection():
    print(f"Probing API Root: {API_URL}")
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        data = response.json()
        print("Root Connection Successful!")
        # This will show us the available main categories
        for folder in data:
            print(f"Folder ID: {folder['id']} | {folder['text']}")
    except Exception as e:
        print(f"Root Probe failed: {e}")

if __name__ == "__main__":
    check_Connection()