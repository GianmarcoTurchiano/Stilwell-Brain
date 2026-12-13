import io
import json
import base64
from sys import argv
from typing import Union

import numpy as np
from numpy.typing import NDArray
from PIL import Image

from layers.retina import retina_layer
from layers.v1 import v1_layer
from layers.v2 import v2_layer
from layers.v3 import v3_layer
from layers.it import it_layer

def _list_convert(activations: dict[str, NDArray[np.bool_]]) -> dict[str, list]:
    for label, ndarray in activations.items():
        activations[label] = ndarray.tolist()

    return activations

def preprocess_image(image: Image):
    background = Image.new('RGBA', image.size, 'white')
    image = Image.alpha_composite(background, image)
    image = image.convert('L')

    return image

def infer(image: Image) -> dict[str, Union[list, dict[str, list]]]:
    rt_out = retina_layer(image)
    v1_out = v1_layer(rt_out)
    v2_out = v2_layer(v1_out)
    v3_out = v3_layer(v2_out)
    it_out = it_layer(v3_out)

    return {
        'retina': rt_out.tolist(),
        'activations': _list_convert(v1_out | v2_out | v3_out),
        'predictions': it_out
    }

def web_inference(data_url: str) -> str:
    _, b64_str = data_url.split(",", 1)
    b64_data = base64.b64decode(b64_str)
    b64_data_stream = io.BytesIO(b64_data)
    raw_image = Image.open(b64_data_stream)
    image = preprocess_image(raw_image)
    results = infer(image)
    return json.dumps(results, indent=2)

if __name__ == '__main__':
    if len(argv) < 2:
        script_filename = argv[0]
        print(f'Usage: python {script_filename!r} <image_path>')
        exit(1)

    image_path = argv[1]
    image = Image.open(image_path)
    image = preprocess_image(image)

    results = infer(image)
    predictions = results['predictions']

    if len(predictions) == 0:
        print(f'Unable to identify a digit in the input image {image_path!r}.')
        exit(1)
    else:
        print(f'The digit depicted in the input image {image_path!r} is a {predictions[0]}.')
        exit(0)