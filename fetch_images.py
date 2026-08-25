import csv
import urllib.request
import re
import time
import os

INPUT_CSV = "data.csv"
OUTPUT_CSV = "data_updated.csv"

def fetch_amazon_image(asin):
    url = f"https://www.amazon.co.uk/dp/{asin}"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        html = urllib.request.urlopen(req).read().decode('utf-8')
        # Try to find the large image URL in the Amazon image gallery JSON
        match = re.search(r'"large":"(https://m\.media-amazon\.com/images/I/[^"]+\.jpg)"', html)
        if match:
            return match.group(1)
        # Fallback to highRes
        match2 = re.search(r'"hiRes":"(https://m\.media-amazon\.com/images/I/[^"]+\.jpg)"', html)
        if match2:
            return match2.group(1)
        print(f"Regex didn't match for ASIN {asin}")
        return None
    except Exception as e:
        print(f"Error fetching {asin}: {e}")
        return None

def main():
    rows = []
    with open(INPUT_CSV, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        for row in reader:
            asin = row.get('asin')
            if asin:
                print(f"Fetching image for {row['product_name']} (ASIN: {asin})...")
                img_url = fetch_amazon_image(asin)
                if img_url:
                    print(f"Found: {img_url}")
                    row['image_url'] = img_url
                else:
                    print(f"Failed to find image for {asin}")
            rows.append(row)
            time.sleep(2)
            
    with open(OUTPUT_CSV, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
        
    os.replace(OUTPUT_CSV, INPUT_CSV)
    print("Updated data.csv")

if __name__ == "__main__":
    main()
