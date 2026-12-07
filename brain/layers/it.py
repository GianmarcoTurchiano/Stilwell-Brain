import numpy as np
from numpy.typing import NDArray

from .v3 import _V3DigitLabel

_IT_PRIORITY_QUEUE = [8, 9, 6, 4, 3, 5, 2, 0, 7, 1]
_IT_N_DIGITS = len(_IT_PRIORITY_QUEUE)

def _detected_digits(v3_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    detected_digits = np.zeros((_IT_N_DIGITS,), dtype=np.bool_)

    for i, label in enumerate(_V3DigitLabel):
        for detected_prototype in v3_out[label.value]:
            detected_digits[i] |= detected_prototype

    return detected_digits

def _predict(detected_digits: NDArray[np.bool_]) -> list[int]:
    predictions = []

    for n in _IT_PRIORITY_QUEUE:
        if detected_digits[n]:
            predictions.append(n)

    return predictions

def it_layer(v3_out: dict[str, NDArray[np.bool_]]) -> list[int]:
    detected_digits = _detected_digits(v3_out)
    predictions = _predict(detected_digits)

    return predictions