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


_V3_DIGIT_PROTOTYPE_N_ROWS = 3
_V3_DIGIT_1_PROTOTYPE_N_ROWS = 5

class _V3DigitLabel(str, Enum):
    ZERO = "v3-digit-0-label"
    ONE = "v3-digit-1-label"
    TWO = "v3-digit-2-label"
    THREE = "v3-digit-3-label"
    FOUR = "v3-digit-4-label"
    FIVE = "v3-digit-5-label"
    SIX = "v3-digit-6-label"
    SEVEN = "v3-digit-7-label"
    EIGHT = "v3-digit-8-label"
    NINE = "v3-digit-9-label"

def _v3_zeroes(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]
    up_left_facing_angles = v2_out[_V2_UP_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = i + _V1_SHORT_LINE_LENGTH - 1
        k = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = long_vertical_lines[i] and long_vertical_lines[j] and down_left_facing_angles[0][i] and up_left_facing_angles[k][i]

    return digit_prototypes

def _v3_ones(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_1_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]

    for i in range(_V3_DIGIT_1_PROTOTYPE_N_ROWS):
        digit_prototypes[i] = long_vertical_lines[i]

    return digit_prototypes

def _v3_twos(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)
    
    down_right_facing_angles = v2_out[_V2_DOWN_RIGHT_FACING_ANGLE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = down_left_facing_angles[0][i] and down_right_facing_angles[j][i] and up_right_facing_angles[j][i]

    return digit_prototypes

def _v3_threes(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]
    up_left_facing_angles = v2_out[_V2_UP_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = down_left_facing_angles[0][i] and up_left_facing_angles[0][i] and up_left_facing_angles[j][i]

    return digit_prototypes

def _v3_fours(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = i + _V1_SHORT_LINE_LENGTH - 1
        digit_prototypes[i] = long_vertical_lines[j] and up_right_facing_angles[0][i]

    return digit_prototypes

def _v3_fives(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)
    
    down_right_facing_angles = v2_out[_V2_DOWN_RIGHT_FACING_ANGLE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]
    up_left_facing_angles = v2_out[_V2_UP_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = down_right_facing_angles[0][i] and down_left_facing_angles[j][i] and up_left_facing_angles[j][i]

    return digit_prototypes

def _v3_sixes(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)
    
    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = long_vertical_lines[i] and up_right_facing_angles[j][i] and down_left_facing_angles[j][i]
        
    return digit_prototypes

def _v3_sevens(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = i + _V1_SHORT_LINE_LENGTH - 1
        digit_prototypes[i] = long_vertical_lines[j] and down_left_facing_angles[0][i]

    return digit_prototypes

def _v3_eights(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    down_right_facing_angles = v2_out[_V2_DOWN_RIGHT_FACING_ANGLE_LABEL]
    up_left_facing_angles = v2_out[_V2_UP_LEFT_FACING_ANGLE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = _V2_ANGLE_N_ROWS - 1
        digit_prototypes[i] = up_left_facing_angles[j][i] and up_right_facing_angles[j][i] and up_left_facing_angles[0][i] and down_right_facing_angles[0][i]

    return digit_prototypes

def _v3_nines(v2_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    digit_prototypes = np.zeros((_V3_DIGIT_PROTOTYPE_N_ROWS,), dtype=bool)

    long_vertical_lines = v2_out[_V2_LONG_VERTICAL_LINE_LABEL]
    up_right_facing_angles = v2_out[_V2_UP_RIGHT_FACING_ANGLE_LABEL]
    down_left_facing_angles = v2_out[_V2_DOWN_LEFT_FACING_ANGLE_LABEL]

    for i in range(_V3_DIGIT_PROTOTYPE_N_ROWS):
        j = i + _V1_SHORT_LINE_LENGTH - 1
        digit_prototypes[i] = long_vertical_lines[j] and up_right_facing_angles[0][i] and down_left_facing_angles[0][i]

    return digit_prototypes

def v3_layer(v2_out: dict[str, NDArray[np.bool_]]) -> dict[str, NDArray[np.bool_]]:    
    return {
        _V3DigitLabel.ZERO: _v3_zeroes(v2_out),
        _V3DigitLabel.ONE: _v3_ones(v2_out),
        _V3DigitLabel.TWO: _v3_twos(v2_out),
        _V3DigitLabel.THREE: _v3_threes(v2_out),
        _V3DigitLabel.FOUR: _v3_fours(v2_out),
        _V3DigitLabel.FIVE: _v3_fives(v2_out),
        _V3DigitLabel.SIX: _v3_sixes(v2_out),
        _V3DigitLabel.SEVEN: _v3_sevens(v2_out),
        _V3DigitLabel.EIGHT: _v3_eights(v2_out),
        _V3DigitLabel.NINE: _v3_nines(v2_out),
    }