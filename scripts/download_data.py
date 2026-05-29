"""
Downloads and organizes the PlantVillage tomato disease dataset.
Run from the project root: python scripts/download_data.py
"""
import os
import subprocess
import shutil

REPO_URL = "https://github.com/savarsinha123/plant-village-tomato.git"
TMP_DIR = "/tmp/plantvillage_download"

CLASS_MAP = {
    "Tomato_healthy": "h",
    "Tomato_Bacterial_spot": "b",
    "Tomato__Tomato_YellowLeaf__Curl_Virus": "v",
    "Tomato_Late_blight": "l",
}

SPLITS = {
    "train": "train/train",
    "test": "test/test",
}

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def clone_dataset():
    if os.path.exists(TMP_DIR):
        shutil.rmtree(TMP_DIR)
    print("Cloning PlantVillage dataset (sparse)...")
    subprocess.run(["git", "clone", "--depth=1", "--filter=blob:none", "--sparse",
                    REPO_URL, TMP_DIR], check=True)
    sparse_dirs = []
    for split in SPLITS:
        for folder in CLASS_MAP:
            sparse_dirs.append(f"dataset/{split}/{folder}")
    subprocess.run(["git", "sparse-checkout", "set"] + sparse_dirs,
                   cwd=TMP_DIR, check=True)


def organize_images():
    for split, dst_rel in SPLITS.items():
        dst_dir = os.path.join(BASE_DIR, dst_rel)
        os.makedirs(dst_dir, exist_ok=True)
        total = 0
        for folder, prefix in CLASS_MAP.items():
            src_dir = os.path.join(TMP_DIR, "dataset", split, folder)
            if not os.path.exists(src_dir):
                print(f"  WARNING: {src_dir} not found")
                continue
            files = [f for f in os.listdir(src_dir)
                     if f.lower().endswith((".jpg", ".jpeg", ".png"))]
            for i, fname in enumerate(files):
                ext = os.path.splitext(fname)[1].lower()
                if ext == ".jpeg":
                    ext = ".jpg"
                new_name = f"{prefix}_{split}_{i:04d}{ext}"
                shutil.copy2(os.path.join(src_dir, fname),
                             os.path.join(dst_dir, new_name))
                total += 1
            print(f"  [{split}] {folder}: {len(files)} images")
        print(f"  {split} total: {total}")


if __name__ == "__main__":
    clone_dataset()
    organize_images()
    shutil.rmtree(TMP_DIR, ignore_errors=True)
    print("\nDone. Dataset ready in train/train/ and test/test/")
