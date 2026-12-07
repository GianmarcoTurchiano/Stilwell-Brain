from PIL import Image
import numpy as np
from numpy.typing import NDArray

_RETINA_PIXELS_THRESHOLD = 32
_RETINA_N_PATCHES = 5

def _divide_into_patches(drawn: NDArray[np.bool_], width: int, height: int) -> NDArray[np.bool_]:
    patch_h = height // _RETINA_N_PATCHES
    patch_w = width // _RETINA_N_PATCHES

    grouped_pixels = drawn.reshape(_RETINA_N_PATCHES, patch_h, _RETINA_N_PATCHES, patch_w)
    
    return grouped_pixels.swapaxes(1, 2)

def _resize_to_patch_multiple(image: Image) -> Image:
    width, height = image.size

    if width != height:
        raise ValueError("Input image must be square")

    new_width = max(_RETINA_N_PATCHES, round(width / _RETINA_N_PATCHES) * _RETINA_N_PATCHES)
    new_height = max(_RETINA_N_PATCHES, round(height / _RETINA_N_PATCHES) * _RETINA_N_PATCHES)
    
    if (width, height) != (new_width, new_height):
        image = image.resize((new_width, new_height), Image.Resampling.BILINEAR)
    
    return image, new_width, new_height

def retina_layer(image: Image) -> NDArray[np.bool_]:
    new_image, width, height = _resize_to_patch_multiple(image)

    pixels = np.asarray(new_image)
    patches = _divide_into_patches(pixels < _RETINA_PIXELS_THRESHOLD, width, height)
    r_out = np.any(patches, axis=(2, 3))

    return r_out