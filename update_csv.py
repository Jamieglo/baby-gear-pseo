import csv

data = {
    'B085VPRFR7': 'https://m.media-amazon.com/images/I/61PNPeVKu2L.jpg',
    'B07N1Q5M7R': 'https://m.media-amazon.com/images/I/81G7Rvqm+JL.jpg',
    'B07Q6PXZL5': 'https://m.media-amazon.com/images/I/71qhkSlgoBL.jpg',
    'B01LZZO4L4': 'https://m.media-amazon.com/images/I/81xRvCM2JeL.jpg',
    'B00IOGIM9S': 'https://m.media-amazon.com/images/I/31UA3+t+oGL.jpg'
}

rows = []
with open('data.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    for row in reader:
        asin = row.get('asin')
        if asin in data:
            row['image_url'] = data[asin]
        rows.append(row)

with open('data.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Updated data.csv with high-res images")
