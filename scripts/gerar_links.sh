#!/bin/bash
# Regenera todos os links de checkout InfinitePay
cd "$(dirname "$0")/.."
python3 -c "
import json, subprocess

API = 'https://api.infinitepay.io/invoices/public/checkout/links'

with open('products.json') as f:
    products = json.load(f)

for i, p in enumerate(products):
    payload = json.dumps({'handle': 'pedro_terra', 'items': [{'description': p['name'], 'quantity': 1, 'price': p['price']}]})
    r = subprocess.run(['curl', '-s', '-X', 'POST', API, '-H', 'Content-Type: application/json', '-d', payload], capture_output=True, text=True)
    data = json.loads(r.stdout)
    p['checkout'] = data.get('url', '#')
    print(f'  [{i+1}/{len(products)}] {p[\"name\"]}')

with open('products.json', 'w') as f:
    json.dump(products, f, ensure_ascii=False, indent=2)
print('Done')
"
