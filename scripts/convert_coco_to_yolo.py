import json
import os
from tqdm import tqdm


json_file = 'datasets/product_images/instances_train2019.json'
images_dir = 'datasets/product_images/test2019'
labels_dir = 'datasets/product_images/labels'

os.makedirs(labels_dir, exist_ok=True)

# Load JSON
with open(json_file) as f:
    data = json.load(f)

# Category mapping
categories = data['categories']
cat_map = {cat['id']: i for i, cat in enumerate(categories)}

# Image mapping
images = {img['id']: img for img in data['images']}

# Create empty label files
for img in images.values():
    label_path = os.path.join(labels_dir, img['file_name'].replace('.jpg', '.txt'))
    open(label_path, 'w').close()

# Convert annotations
for ann in tqdm(data['annotations']):
    img_id = ann['image_id']
    bbox = ann['bbox']
    cat_id = ann['category_id']

    img = images[img_id]
    img_w = img['width']
    img_h = img['height']

    x, y, w, h = bbox

    x_center = (x + w / 2) / img_w
    y_center = (y + h / 2) / img_h
    w /= img_w
    h /= img_h

    line = f"{cat_map[cat_id]} {x_center} {y_center} {w} {h}\n"

    label_file = os.path.join(labels_dir, img['file_name'].replace('.jpg', '.txt'))

    with open(label_file, 'a') as f:
        f.write(line)

print("Conversion DONE!")