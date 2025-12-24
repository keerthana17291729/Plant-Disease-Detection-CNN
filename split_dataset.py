# Run it only once to split the dataset into train, val, and test sets
import os
import shutil
import random

SOURCE_DIR = "dataset/train"
BASE_DIR = "dataset"

SPLIT = {
    "train": 0.7,
    "val": 0.15,
    "test": 0.15
}

classes = ["Healthy", "Diseased"]

for cls in classes:
    src_path = os.path.join(SOURCE_DIR, cls)
    images = os.listdir(src_path)
    random.shuffle(images)

    total = len(images)
    train_end = int(total * SPLIT["train"])
    val_end = train_end + int(total * SPLIT["val"])

    split_data = {
        "train": images[:train_end],
        "val": images[train_end:val_end],
        "test": images[val_end:]
    }

    for split, files in split_data.items():
        dest_dir = os.path.join(BASE_DIR, split, cls)
        os.makedirs(dest_dir, exist_ok=True)

        for file in files:
            src_file = os.path.join(src_path, file)
            dest_file = os.path.join(dest_dir, file)
            shutil.move(src_file, dest_file)

print("Dataset split completed successfully")
