from enum import Enum

import numpy as np
from numpy.typing import NDArray

from .v1 import _V1_SHORT_LINE_LENGTH
from .v2 import (
    _V2_DOWN_RIGHT_FACING_ANGLE_LABEL,
    _V2_DOWN_LEFT_FACING_ANGLE_LABEL,
    _V2_UP_LEFT_FACING_ANGLE_LABEL,
    _V2_LONG_VERTICAL_LINE_LABEL,
    _V2_UP_RIGHT_FACING_ANGLE_LABEL,

    _V2_ANGLE_N_ROWS
)


_V4_DIGIT_PROTOTYPE_N_ROWS = 3
_V4_DIGIT_1_PROTOTYPE_N_ROWS = 5

class _V4DigitLabel(str, Enum):
    ZERO = "v4-digit-0-label"
    ONE = "v4-digit-1-label"
    TWO = "v4-digit-2-label"
    THREE = "v4-digit-3-label"
    FOUR = "v4-digit-4-label"
    FIVE = "v4-digit-5-label"
    SIX = "v4-digit-6-label"
    SEVEN = "v4-digit-7-label"
    EIGHT = "v4-digit-8-label"
    NINE = "v4-digit-9-label"

def _v4_zeroes(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]
    up_left_facing_angles = v2_out[_V2_UP_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = i + _V1_SHORT_LINE_LENGTH - 1
        k = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = long_vertical_lines[i] and long_vertical_lines[j] and down_left_facing_angles[0][i] and up_left_facing_angles[k][i]

    return digit_prototypes

def _v4_ones(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_1_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]

    for i in range(_V4_DIGIT_1_PROTOTYPE_N_ROWS):
        digit_prototypes[i] = long_vertical_lines[i]

    return digit_prototypes

def _v4_twos(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)
    
    down_right_facing_angles = v2_out[_V2_DOWN_RIGHT_FACING_ANGLE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = down_left_facing_angles[0][i] and down_right_facing_angles[j][i] and up_right_facing_angles[j][i]

    return digit_prototypes

def _v4_threes(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]
    up_left_facing_angles = v2_out[_V2_UP_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = down_left_facing_angles[0][i] and up_left_facing_angles[0][i] and up_left_facing_angles[j][i]

    return digit_prototypes

def _v4_fours(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = i + _V1_SHORT_LINE_LENGTH - 1
        digit_prototypes[i] = long_vertical_lines[j] and up_right_facing_angles[0][i]

    return digit_prototypes

def _v4_fives(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)
    
    down_right_facing_angles = v2_out[_V2_DOWN_RIGHT_FACING_ANGLE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]
    up_left_facing_angles = v2_out[_V2_UP_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = down_right_facing_angles[0][i] and down_left_facing_angles[j][i] and up_left_facing_angles[j][i]

    return digit_prototypes

def _v4_sixes(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)
    
    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = long_vertical_lines[i] and up_right_facing_angles[j][i] and down_left_facing_angles[j][i]
        
    return digit_prototypes

def _v4_sevens(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = i + _V1_SHORT_LINE_LENGTH - 1
        digit_prototypes[i] = long_vertical_lines[j] and down_left_facing_angles[0][i]

    return digit_prototypes

def _v4_eights(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    down_right_facing_angles = v2_out[_V2_DOWN_RIGHT_FACING_ANGLE_LABEL]
    up_left_facing_angles = v2_out[_V2_UP_LEFT_FACING_ANGLE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = up_left_facing_angles[j][i] and up_right_facing_angles[j][i] and up_left_facing_angles[0][i] and down_right_facing_angles[0][i]

    return digit_prototypes

def _v4_nines(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V4_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V4_DIGIT_PROTOTYPE_N_ROWS):
        j = i + _V1_SHORT_LINE_LENGTH - 1
        digit_prototypes[i] = long_vertical_lines[j] and up_right_facing_angles[0][i] and down_left_facing_angles[0][i]

    return digit_prototypes

def v4_layer(v2_out: dict[str, NDArray[np.bool_]]) -> dict[str, NDArray[np.bool_]]:    
    return {
        _V4DigitLabel.ZERO: _v4_zeroes(v2_out),
        _V4DigitLabel.ONE: _v4_ones(v2_out),
        _V4DigitLabel.TWO: _v4_twos(v2_out),
        _V4DigitLabel.THREE: _v4_threes(v2_out),
        _V4DigitLabel.FOUR: _v4_fours(v2_out),
        _V4DigitLabel.FIVE: _v4_fives(v2_out),
        _V4DigitLabel.SIX: _v4_sixes(v2_out),
        _V4DigitLabel.SEVEN: _v4_sevens(v2_out),
        _V4DigitLabel.EIGHT: _v4_eights(v2_out),
        _V4DigitLabel.NINE: _v4_nines(v2_out),
    }