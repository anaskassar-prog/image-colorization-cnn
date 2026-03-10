import os
import cv2

DATASET_PATH = "data"
VALID_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")


def load_image_paths(folder_path):
    image_paths = []

    if not os.path.exists(folder_path):
        print(f"Folder not found: {folder_path}")
        return image_paths

    for file_name in os.listdir(folder_path):
        if file_name.lower().endswith(VALID_EXTENSIONS):
            full_path = os.path.join(folder_path, file_name)
            image_paths.append(full_path)

    return image_paths


def preview_images(image_paths, max_images=5):
    if len(image_paths) == 0:
        print("No images found in the dataset folder.")
        return

    print(f"Found {len(image_paths)} image(s).\n")

    for i, image_path in enumerate(image_paths[:max_images], start=1):
        image = cv2.imread(image_path)

        if image is None:
            print(f"{i}. Could not read: {image_path}")
            continue

        height, width, channels = image.shape
        print(f"{i}. {os.path.basename(image_path)} -> {width}x{height}, channels={channels}")


if __name__ == "__main__":
    paths = load_image_paths(DATASET_PATH)
    preview_images(paths)