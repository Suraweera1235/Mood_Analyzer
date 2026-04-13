import os
import random
import shutil

# Paths
images_dir = 'datasets/product_images/test2019'
labels_dir = 'datasets/product_images/labels'

train_img_dir = 'datasets/product_images/train/images'
train_lbl_dir = 'datasets/product_images/train/labels'
val_img_dir = 'datasets/product_images/val/images'
val_lbl_dir = 'datasets/product_images/val/labels'

# Create folders
for d in [train_img_dir, train_lbl_dir, val_img_dir, val_lbl_dir]:
    os.makedirs(d, exist_ok=True)

# Get all images
images = [f for f in os.listdir(images_dir) if f.endswith('.jpg')]

# Shuffle
random.shuffle(images)

# Split 80/20
split_index = int(0.8 * len(images))
train_images = images[:split_index]
val_images = images[split_index:]

def move_files(image_list, img_dest, lbl_dest):
    for img in image_list:
        label = img.replace('.jpg', '.txt')

        shutil.copy(os.path.join(images_dir, img), os.path.join(img_dest, img))
        if os.path.exists(os.path.join(labels_dir, label)):
            shutil.copy(os.path.join(labels_dir, label), os.path.join(lbl_dest, label))

# Move files
move_files(train_images, train_img_dir, train_lbl_dir)
move_files(val_images, val_img_dir, val_lbl_dir)

print(" Dataset split completed!")