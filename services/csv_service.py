# services/csv_service.py
import csv
import random

#this pulls from a .csv, but it can pull from a Google Sheet or SQL
def load_items(filename="data/items.csv"):
    items = []
    with open(filename, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            items.append(row)
    return items

#filter items here?
_items_cache = load_items()

# #or here?
# def get_random_item():
#     return random.choice(_items_cache)

def get_items(category=None):
    if category:
        return [i for i in _items_cache if i['Category'].lower() == category.lower()]
    return _items_cache

def draw_items(items, count=1, duplicates=False):
    if not items:
        return []

    if count == 0:
        return items  # draw all possibilities

    if duplicates:
        return [random.choice(items) for _ in range(count)]
    else:
        return random.sample(items, min(count, len(items)))