import gzip
import struct
from sys import argv
from pathlib import Path
from urllib import request

import numpy as np
from tqdm import tqdm
from PIL import Image, ImageOps

from inference import infer

DEFAULT_BASE_URL = 'https://ossci-datasets.s3.amazonaws.com/mnist/'

TEST_IMAGES_FILE_NAME = 't10k-images-idx3-ubyte.gz'
TEST_LABELS_FILE_NAME = 't10k-labels-idx1-ubyte.gz'

TRAIN_IMAGES_FILE_NAME = 'train-images-idx3-ubyte.gz'
TRAIN_LABELS_FILE_NAME = 'train-labels-idx1-ubyte.gz'

CACHE_DIR_PATH = './.mnist'

IMAGES_MAGIC = 2051
LABELS_MAGIC = 2049

def _download(base_url: str, dir_path: Path, filename: str):
    path = dir_path / filename

    if path.exists():
        path = str(path)
        print(f'Found {path!r}. Skipping download.')
        return

    url = f'{base_url}/{filename}'

    print(f'Downloading from {url!r}...')

    request.urlretrieve(url, path)

    path = str(path)
    print(f'Saved as {path!r}.')

def _load(dir_path: Path, images_filename: str, labels_filename: str):
    images_file_path = dir_path / images_filename

    with gzip.open(images_file_path, 'rb') as f:
        header = f.read(16)
        magic, images_count, rows, cols = struct.unpack('>IIII', header)

        if magic != IMAGES_MAGIC:
            raise ValueError(f'Expected image magic {IMAGES_MAGIC}, got {magic}')
        
        buffer = f.read()
        images = np.frombuffer(buffer, dtype=np.uint8)
        images = images.reshape(images_count, rows, cols)
    
    labels_file_path = dir_path / labels_filename

    with gzip.open(labels_file_path, 'rb') as f:
        header = f.read(8)
        magic, labels_count = struct.unpack('>II', header)

        if magic != LABELS_MAGIC:
            raise ValueError(f'Expected label magic {LABELS_MAGIC}, got {magic}')
        
        if labels_count != images_count:
            raise ValueError(f'Label count {labels_count} != image count {images_count}')

        buffer = f.read()
        labels = np.frombuffer(buffer, dtype=np.uint8)

    return images, labels

def _process_image(array: np.ndarray):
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

def _infer(images: np.ndarray, labels: np.ndarray):
    (n_labels,) = np.unique(labels).shape

    total = len(labels)
    correct = 0
    unclassified = 0
    class_correct = [0] * n_labels
    class_total = [0] * n_labels

    for image, label in tqdm(zip(images, labels), total=total, leave=False):
        class_total[label] += 1

        image = _process_image(image)
        results = infer(image)

        predictions = results['predictions']

        if not predictions:
            unclassified += 1
            continue

        prediction = predictions[0]

        if prediction == label:
            correct += 1
            class_correct[label] += 1

    return total, correct, unclassified, class_correct, class_total

def _evaluate(total: int, correct: int, unclassified: int, class_correct: list[int], class_total: list[int]):
    global_accuracy = (correct / total) * 100
    unclassified_rate = (unclassified / total) * 100

    print(f'Global Accuracy: {global_accuracy:.2f}%\t({correct} / {total})')
    print(f'Unclassified: {unclassified_rate:.2f}%\t({unclassified} / {total})')

    print('\nClass-wise Accuracy:')
    for i, tot in enumerate(class_total):
        corr = class_correct[i]
        accuracy = (corr / tot) * 100
        print(f'Digit {i}: {accuracy:.2f}%\t({corr} / {tot})')

def _test(base_url: str, cache_dir_path: Path, images_filename: str, labels_filename: str):
    _download(base_url, cache_dir_path, images_filename)
    _download(base_url, cache_dir_path, labels_filename)

    print()

    images, labels = _load(cache_dir_path, images_filename, labels_filename)

    results = _infer(images, labels)

    _evaluate(*results)    

if __name__ == '__main__':
    if len(argv) < 1:
        base_url = argv[1]
    else:
        base_url = DEFAULT_BASE_URL

    base_url = base_url.rstrip('/')

    cache_dir_path = Path(CACHE_DIR_PATH)
    cache_dir_path.mkdir(parents=True, exist_ok=True)

    print('Train Dataset')

    _test(base_url, cache_dir_path, TRAIN_IMAGES_FILE_NAME, TRAIN_LABELS_FILE_NAME)

    print('\nTest Dataset')

    _test(base_url, cache_dir_path, TEST_IMAGES_FILE_NAME, TEST_LABELS_FILE_NAME)