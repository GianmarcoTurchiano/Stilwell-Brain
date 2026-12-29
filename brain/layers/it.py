import numpy as np
from numpy.typing import NDArray

from .v4 import _V4DigitLabel

_IT_PRIORITY_QUEUE = [8, 9, 6, 4, 3, 5, 2, 0, 7, 1]
_IT_N_DIGITS = len(_IT_PRIORITY_QUEUE)

def _detected_digits(v4_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    detected_digits = np.zeros((_IT_N_DIGITS,), dtype=np.bool_)

    for i, label in enumerate(_V4DigitLabel):
        for detected_prototype in v4_out[label.value]:
            detected_digits[i] |= detected_prototype

    return detected_digits

def _match(detected_digits: NDArray[np.bool_]) -> list[int]:
    matches = []

    for n in _IT_PRIORITY_QUEUE:
        if detected_digits[n]:
            matches.append(n)

    return matches

def it_layer(v4_out: dict[str, NDArray[np.bool_]]) -> list[int]:
    detected_digits = _detected_digits(v4_out)
    matches = _match(detected_digits)

    return matches