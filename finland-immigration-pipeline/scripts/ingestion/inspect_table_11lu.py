import requests

# Direct link to the table containing Education data
API_URL = "https://kototietokanta.stat.fi/PXWeb/api/v1/en/Kototietokanta/tyokay/kansal/paa/006_koto_kansal_tyokay_11lu.px"

def explore_table_11lu():
    print(f"Inspecting Table 11lu: {API_URL}")
    
    headers = {
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"
    }
    
    try:
        response = requests.get(API_URL, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        print(f" Table Title: {data['title']}\n")
        
        # We want to see the specific codes for Education and Nationality
        for var in data['variables']:
            print(f"Variable: {var['text']} (Code: {var['code']})")
            # Show the first 5 values to see the format
            samples = list(zip(var['values'], var['valueTexts']))[:5]
            for val_code, val_text in samples:
                print(f"   - {val_code}: {val_text}")
            print("-" * 30)
            
    except Exception as e:
        print(f"Inspection failed: {e}")

if __name__ == "__main__":
    explore_table_11lu()