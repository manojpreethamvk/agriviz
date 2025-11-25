# scripts/prepare_dataset.py
import os, shutil, random
from glob import glob

random.seed(42)
SRC_BASE = "dataset_raw/PlantVillage"  # adjust if dataset folder name differs
DST = "dataset"

def make_splits(src, dst, train_ratio=0.7, val_ratio=0.15):
    os.makedirs(dst, exist_ok=True)
    classes = [d for d in os.listdir(src) if os.path.isdir(os.path.join(src, d))]
    for cls in classes:
        cls_path = os.path.join(src, cls)
        images = glob(os.path.join(cls_path, "*.jpg")) + glob(os.path.join(cls_path, "*.JPG")) + glob(os.path.join(cls_path, "*.png"))
        if len(images) == 0:
            continue
        random.shuffle(images)
        n = len(images)
        n_train = int(n * train_ratio)
        n_val = int(n * val_ratio)
        splits = {
            "train": images[:n_train],
            "val": images[n_train:n_train+n_val],
            "test": images[n_train+n_val:]
        }
        for split_name, files in splits.items():
            out_dir = os.path.join(dst, split_name, cls)
            os.makedirs(out_dir, exist_ok=True)
            for f in files:
                shutil.copy(f, out_dir)

if __name__ == "__main__":
    if not os.path.exists(SRC_BASE):
        print("Error: adjust SRC_BASE in script to the actual dataset path.")
    else:
        make_splits(SRC_BASE, DST)
        print("Dataset prepared in 'dataset/'")
