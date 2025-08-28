import json
import os
from pathlib import Path
from datetime import datetime
import subprocess

CATEGORIES_INFO = {
    'All_Beauty': {'reviews': 701.5e3, 'users': 632.0e3, 'items': 112.6e3},
    'Amazon_Fashion': {'reviews': 2.5e6, 'users': 2.0e6, 'items': 825.9e3},
}

def check_local_files():
    data_dir = Path.cwd() / 'data' / 'raw'
    inventory = []
    
    # Check reviews and metadata directories
    review_dir = data_dir / 'reviews'
    meta_dir = data_dir / 'metadata'
    
    for category in CATEGORIES_INFO.keys():
        review_file = review_dir / f'{category}.jsonl.gz'
        meta_file = meta_dir / f'meta_{category}.jsonl.gz'
        
        inventory.append({
            'category': category,
            'expected_reviews': int(CATEGORIES_INFO[category]['reviews']),
            'review_file_exists': review_file.exists(),
            'meta_file_exists': meta_file.exists(),
            'review_file_size_mb': round(review_file.stat().st_size / 1e6, 2) if review_file.exists() else 0,
            'meta_file_size_mb': round(meta_file.stat().st_size / 1e6, 2) if meta_file.exists() else 0,
            'status': 'ready' if review_file.exists() and meta_file.exists() else 'incomplete'
        })
    
    return inventory

# Generate inventory
inventory = check_local_files()

print("\n=== Amazon Reviews 2023 Dataset Inventory ===")
print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

for item in inventory:
    print(f"Category: {item['category']}")
    print(f"  Status: {item['status']}")
    print(f"  Reviews: {item['review_file_size_mb']}MB ({item['expected_reviews']:,} expected)")
    print(f"  Metadata: {item['meta_file_size_mb']}MB")
    print()

# Save inventory
with open('data_inventory.json', 'w') as f:
    json.dump(inventory, f, indent=2)
print("Inventory saved to data_inventory.json")
