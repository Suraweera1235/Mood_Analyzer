import json

with open('datasets/product_images/instances_train2019.json') as f:
    data = json.load(f)

for cat in data['categories']:
    print(cat['name'])