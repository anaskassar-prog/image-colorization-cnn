import os
import cv2

DATASET_PATH = "data"
OUTPUT_SIZE = 128

VALID_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")


def load_images(folder):
    images = []

    for file in os.listdir(folder):
        if file.lower().endswith(VALID_EXTENSIONS):
            path = os.path.join(folder, file)
            img = cv2.imread(path)

            if img is None:
                continue

            images.append(img)

    return images


def preprocess_images(images):
    processed = []

    for img in images:
        # Resize
        img = cv2.resize(img, (OUTPUT_SIZE, OUTPUT_SIZE))

        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        processed.append(gray)

    return processed


if __name__ == "__main__":
    images = load_images(DATASET_PATH)

    print("Loaded images:", len(images))

    processed = preprocess_images(images)

    print("Processed images:", len(processed))
    print("Image size:", processed[0].shape)