import csv
import os
import urllib.parse

# Config
AMAZON_TRACKING_ID = "babygear25-21"
OUTPUT_DIR = "output"
INPUT_CSV = "data.csv"

def generate_html():
    # Ensure the output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # HTML Template
    html_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="google-site-verification" content="t_cLvLaQeHhhwwosGx68zP6kvHr2OXH1l5Uvcs0F52I" />
    <title>{product_name} - {primary_keyword}</title>
    <style>
        :root {{
            --primary-color: #ff9900;
            --primary-hover: #e38800;
            --text-main: #333333;
            --text-muted: #666666;
            --bg-main: #f4f7f6;
            --card-bg: #ffffff;
            --border-color: #e1e8ed;
        }}
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            background-color: var(--bg-main);
            color: var(--text-main);
            line-height: 1.6;
            margin: 0;
            padding: 40px 20px;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
        }}
        .card {{
            background-color: var(--card-bg);
            border-radius: 12px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.06);
            padding: 40px;
            margin-bottom: 30px;
        }}
        h1 {{
            font-size: 2.2rem;
            color: #111;
            margin-top: 0;
            margin-bottom: 10px;
            line-height: 1.2;
        }}
        .keyword-tag {{
            display: inline-block;
            background-color: #eef2f5;
            color: var(--text-muted);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 20px;
        }}
        .intro {{
            font-size: 1.1rem;
            color: #444;
            margin-bottom: 30px;
        }}
        h2 {{
            font-size: 1.5rem;
            color: #222;
            border-bottom: 2px solid var(--bg-main);
            padding-bottom: 10px;
            margin-top: 40px;
        }}
        .use-case {{
            background-color: #f8faff;
            border-left: 4px solid #4a90e2;
            padding: 15px 20px;
            border-radius: 0 8px 8px 0;
            margin-bottom: 30px;
            color: #2c3e50;
        }}
        table.specs {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0 30px;
        }}
        table.specs th, table.specs td {{
            border-bottom: 1px solid var(--border-color);
            padding: 15px 10px;
            text-align: left;
        }}
        table.specs th {{
            color: var(--text-muted);
            font-weight: 600;
            width: 35%;
        }}
        table.specs tr:last-child th, table.specs tr:last-child td {{
            border-bottom: none;
        }}
        .callout {{
            background-color: #fff8e1;
            color: #8f6c00;
            padding: 20px;
            border-radius: 8px;
            margin: 30px 0;
            display: flex;
            align-items: flex-start;
            gap: 15px;
        }}
        .callout-icon {{
            font-size: 1.5rem;
            line-height: 1;
        }}
        .cta-container {{
            text-align: center;
            margin: 40px 0 20px;
        }}
        .cta-button {{
            display: inline-block;
            padding: 16px 36px;
            background-color: var(--primary-color);
            color: #111;
            text-decoration: none;
            font-weight: 700;
            border-radius: 8px;
            font-size: 1.2rem;
            box-shadow: 0 4px 14px rgba(255, 153, 0, 0.3);
            transition: all 0.2s ease;
        }}
        .cta-button:hover {{
            background-color: var(--primary-hover);
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(255, 153, 0, 0.4);
        }}
        .affiliate-disclosure {{
            font-size: 0.85rem;
            color: var(--text-muted);
            margin-top: 15px;
            font-style: italic;
        }}
        .faq-section {{
            margin-top: 40px;
        }}
        .faq-item {{
            margin-bottom: 20px;
        }}
        .faq-question {{
            font-weight: 600;
            color: #222;
            margin-bottom: 8px;
        }}
        .faq-answer {{
            color: var(--text-muted);
        }}
    </style>
</head>
<body>
    <div class="container">
        <!-- Main Product Card -->
        <div class="card">
            <span class="keyword-tag">{primary_keyword}</span>
            {image_tag}
            <h1>{product_name}</h1>
            
            <div class="intro">
                <p>Looking for baby gear that actually fits into a compact hatchback? The <strong>{product_name}</strong> is designed to solve exactly that problem. In this overview, we break down why this is a top choice for maximizing your car's limited boot space without compromising on quality.</p>
            </div>

            <div class="use-case">
                <strong>🎯 Best For:</strong> {constraint_use_case}
            </div>

            <h2>Key Specifications</h2>
            <table class="specs">
                <tr>
                    <th>Core Specification</th>
                    <td>{key_spec}</td>
                </tr>
                <tr>
                    <th>Vehicle Fit</th>
                    <td>Optimized for compact hatchbacks (e.g., Ford C-Max, VW Golf)</td>
                </tr>
            </table>

            <div class="callout">
                <div class="callout-icon">💡</div>
                <div>
                    <strong>Pro Tip:</strong><br>
                    {unique_tip}
                </div>
            </div>

            <div class="cta-container">
                <a href="{tagged_link}" class="cta-button" target="_blank" rel="noopener nofollow">
                    Check Price on Amazon
                </a>
                <div class="affiliate-disclosure">
                    As an Amazon Associate I earn from qualifying purchases.
                </div>
            </div>
        </div>

        <!-- FAQ Card -->
        <div class="card faq-section">
            <h2>Frequently Asked Questions</h2>
            
            <div class="faq-item">
                <div class="faq-question">Will the {product_name} fit in a small hatchback like a Ford C-Max?</div>
                <div class="faq-answer">Yes! It has been specifically highlighted for its compact folded dimensions and intelligent design, making it an excellent choice for vehicles with shallow or limited boot space.</div>
            </div>
            
            <div class="faq-item">
                <div class="faq-question">Why is this recommended over standard-sized alternatives?</div>
                <div class="faq-answer">Standard baby gear often requires collapsing seats or completely dominating your cargo area. The {product_name} is specifically chosen to help preserve your remaining space for groceries and other travel essentials.</div>
            </div>
        </div>
    </div>
</body>
</html>"""

    # Read CSV and generate pages
    with open(INPUT_CSV, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        is_first = True
        for row in reader:
            slug = row['slug']
            primary_keyword = row['primary_keyword']
            product_name = row['product_name']
            constraint_use_case = row['constraint_use_case']
            key_spec = row['key_spec']
            unique_tip = row['unique_tip']
            image_url = row['image_url']
            asin = row['asin']
            
            # Formulate the affiliate URL using a targeted search query structure
            encoded_product_name = urllib.parse.quote_plus(product_name)
            tagged_link = f"https://www.amazon.co.uk/s?k={encoded_product_name}&tag={AMAZON_TRACKING_ID}"
            
            # Handle image_url presence
            if image_url and image_url.strip():
                image_tag = f"<img src='{image_url.strip()}' alt='{product_name}' style='width:100%; max-width:300px; height:auto; border-radius:8px; margin-bottom:15px;'>"
            else:
                image_tag = ""
            
            # Format HTML
            html_content = html_template.format(
                primary_keyword=primary_keyword,
                product_name=product_name,
                constraint_use_case=constraint_use_case,
                key_spec=key_spec,
                unique_tip=unique_tip,
                image_tag=image_tag,
                tagged_link=tagged_link
            )
            
            # Write to output folder
            output_path = os.path.join(OUTPUT_DIR, f"{slug}.html")
            with open(output_path, 'w', encoding='utf-8') as out_f:
                out_f.write(html_content)
            
            print(f"Generated: {output_path}")
            
            # Write first page as index.html in the root folder
            if is_first:
                with open("index.html", 'w', encoding='utf-8') as root_f:
                    root_f.write(html_content)
                print("Generated: index.html (root)")
                is_first = False

if __name__ == "__main__":
    generate_html()