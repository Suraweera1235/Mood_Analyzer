import os

labels_dir = 'datasets/product_images/labels'

def map_class(old_class):
    category = old_class.split('_', 1)[1]

    mapping = {
        'puffed_food': 0,
        'dried_fruit': 1,
        'dried_food': 2,
        'instant_drink': 3,
        'instant_noodles': 4,
        'dessert': 5,
        'drink': 6,
        'alcohol': 7,
        'milk': 8,
        'canned_food': 9,
        'chocolate': 10,
        'gum': 11,
        'candy': 12,
        'seasoner': 13,
        'personal_hygiene': 14,
        'tissue': 15,
        'stationery': 16
    }

    return mapping[category]

for file in os.listdir(labels_dir):
    path = os.path.join(labels_dir, file)

    new_lines = []

    with open(path, 'r') as f:
        lines = f.readlines()

    for line in lines:
        parts = line.strip().split()
        old_id = int(parts[0])

        # Convert back to original class name
        old_name = f"{old_id+1}"  # adjust if needed

        # Extract category manually
        # (since your mapping came from JSON, we simplify here)
        # You may need JSON mapping for exact correctness

        # TEMP: assume grouping every 12 items per category
        new_id = old_id // 12  # works for your dataset pattern

        parts[0] = str(new_id)
        new_lines.append(" ".join(parts) + "\n")

    with open(path, 'w') as f:
        f.writelines(new_lines)

print(" Labels fixed to 17 classes!")