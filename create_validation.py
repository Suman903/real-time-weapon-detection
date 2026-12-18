from pathlib import Path
import random
import shutil

root = Path("Weapon-1")
train_images = root / "train" / "images"
train_labels = root / "train" / "labels"
valid_images = root / "valid" / "images"
valid_labels = root / "valid" / "labels"

if valid_images.exists() or valid_labels.exists():
    raise SystemExit("Validation folder already exists. Stopping safely.")

extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
images = [p for p in train_images.iterdir()
          if p.is_file() and p.suffix.lower() in extensions]

missing = [p.name for p in images
           if not (train_labels / f"{p.stem}.txt").exists()]

if missing:
    raise SystemExit(f"Missing labels for {len(missing)} images. No files moved.")

random.seed(42)
count = round(len(images) * 0.15)
selected = random.sample(images, count)

valid_images.mkdir(parents=True)
valid_labels.mkdir(parents=True)

for img in selected:
    label = train_labels / f"{img.stem}.txt"
    shutil.move(str(img), str(valid_images / img.name))
    shutil.move(str(label), str(valid_labels / label.name))

print(f"Validation split created: {count} image-label pairs")
print(f"Remaining training images: {len(images) - count}")
