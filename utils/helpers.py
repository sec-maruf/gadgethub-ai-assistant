import re

def extract_order_id(text: str):
    match = re.search(r'#ORD-\d+', text.upper())
    return match.group(0) if match else None