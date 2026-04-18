import os
import shutil
from utils import calculate_blur_score, is_blurry

INPUT_FOLDER = "sample_images"
CLEAR_FOLDER = "output/clear"
BLUR_FOLDER = "output/blurred"

THRESHOLD = 100

os.makedirs(CLEAR_FOLDER, exist_ok=True)
os.makedirs(BLUR_FOLDER, exist_ok=True)

for file in os.listdir(INPUT_FOLDER):
    file_path = os.path.join(INPUT_FOLDER, file)

    score = calculate_blur_score(file_path)

    if score is None:
        print(f"Skipping {file}")
        continue

    label = "Blurry" if is_blurry(score, THRESHOLD) else "Clear"

    print(f"{file} -> {label} | Score: {score:.2f}")

    if label == "Blurry":
        shutil.copy(file_path, os.path.join(BLUR_FOLDER, file))
    else:
        shutil.copy(file_path, os.path.join(CLEAR_FOLDER, file))
