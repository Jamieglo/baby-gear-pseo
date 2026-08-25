import urllib.request
import re

def search_amazon(query):
    url = f"https://www.amazon.co.uk/s?k={urllib.parse.quote_plus(query)}"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36',
        'Accept-Language': 'en-GB,en;q=0.9'
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
        
        # Look for the first image that has "s-image" class
        match = re.search(r'class="s-image"[^>]*src="(https://m\.media-amazon\.com/images/I/[^"]+\.jpg)"', html)
        if match:
            return match.group(1)
        print("No s-image found")
    except Exception as e:
        print(e)
    return None

import urllib.parse
print("Babyzen YOYO2:", search_amazon("Babyzen YOYO2"))
print("BabyBjorn Travel Cot Light:", search_amazon("BabyBjorn Travel Cot Light"))
print("Joie i-Spin 360:", search_amazon("Joie i-Spin 360"))
print("Out n About Nipper Double:", search_amazon("Out n About Nipper Double"))
