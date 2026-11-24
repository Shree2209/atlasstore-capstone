"""Data checks for the fictional AtlasStore online shopping website."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors = []
try:
    products = json.loads((root / 'catalog/products.json').read_text())['products']
    filters = json.loads((root / 'catalog/filters.json').read_text())['categories']
    banner = json.loads((root / 'shipping/banner.json').read_text())
    checkout = (root / 'shipping/checkout.txt').read_text().strip()
except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
    raise SystemExit(f'FAIL: invalid AtlasStore fixture data: {exc}')
allowed = {p['category'] for p in products}
skus = [p['sku'] for p in products]
if len(skus) != len(set(skus)):
    errors.append('duplicate SKU')
if any(not isinstance(p['price_usd'], (int, float)) or p['price_usd'] < 0 for p in products):
    errors.append('invalid price')
if not isinstance(filters, list) or len(filters) != len(set(filters)) or not set(filters) <= allowed:
    errors.append('invalid catalogue filters')
if not isinstance(banner.get('message'), str) or not banner['message'].strip():
    errors.append('missing shipping banner text')
if banner.get('free_shipping_threshold_usd') != 75:
    errors.append('unexpected threshold')
if not checkout or 'Delivery information:' not in checkout:
    errors.append('missing checkout label')
if errors:
    print('FAIL: ' + '; '.join(errors))
    raise SystemExit(1)
print(f'PASS: AtlasStore checks ({len(products)} products; {len(filters)} filters; shipping data valid)')
