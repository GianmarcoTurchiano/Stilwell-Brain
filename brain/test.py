import numpy as np
from tqdm import tqdm
from PIL import Image, ImageOps
from sklearn.datasets import fetch_openml
from sklearn.metrics import classification_report

from inference import infer

UNMATCHED_LABEL = -1

def _load_mnist() -> tuple[np.ndarray, np.ndarray]:
    mnist = fetch_openml('mnist_784', version=1, as_frame=False, parser='auto')
    images = mnist.data.astype(np.uint8)
    images_count, pixels = images.shape
    side = int(np.sqrt(pixels))
    images = images.reshape(images_count, side, side)
    labels = mnist.target.astype(np.int64)
    return images, labels

def _process_image(array: np.ndarray) -> Image.Image:
    image = Image.fromarray(array, mode='L')
    bbox = image.getbbox()

    if bbox:
        image = image.crop(bbox)

    width, height = image.size
    max_side = max(width, height)
    square_image = Image.new('L', (max_side, max_side), color=0)

    paste_x = (max_side - width) // 2
    paste_y = (max_side - height) // 2
    square_image.paste(image, (paste_x, paste_y))

    return ImageOps.invert(square_image)

def _infer(images: np.ndarray):
    y_pred: list[int] = []

    for image in tqdm(images, leave=False):
        processed = _process_image(image)
        results = infer(processed)
        matches = results['it']

        if not matches:
            y_pred.append(UNMATCHED_LABEL)
            continue

        y_pred.append(int(matches[0]))

    return np.array(y_pred)

def _evaluate(y_true: np.ndarray, y_pred: np.ndarray):
    matched_mask = (y_pred != UNMATCHED_LABEL)
    matched_count = np.count_nonzero(matched_mask)

    total_count = len(y_true)
    unmatched_count = total_count - matched_count

    unmatched_rate = (unmatched_count / total_count) * 100
    print(f'Unmatched: {unmatched_rate:.2f}% ({unmatched_count} / {total_count})\n')

    report = classification_report(y_true[matched_mask], y_pred[matched_mask])
    print(report)

if __name__ == '__main__':
    X, y_true = _load_mnist()
    y_pred = _infer(X)
    _evaluate(y_true, y_pred)