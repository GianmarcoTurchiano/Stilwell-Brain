import numpy as np
from numpy.typing import NDArray

from .v1 import (
    _V1_SHORT_VERTICAL_LINE_N_COLS,
    _V1_SHORT_VERTICAL_LINE_N_ROWS,
    _V1_SHORT_VERTICAL_LINE_LABEL,
    _V1_SHORT_HORIZONTAL_LINE_LABEL,
    _V1_SHORT_LINE_LENGTH
)
_V2_LONG_VERTICAL_LINE_N_COLS = _V1_SHORT_VERTICAL_LINE_N_COLS

_V2_ANGLE_N_ROWS = 2
_V2_ANGLE_N_COLS = 3

_V2_LONG_VERTICAL_LINE_LABEL = 'v2-long-vertical-lines'
_V2_DOWN_LEFT_FACING_ANGLE_LABEL = 'v2-down-left-facing-angles'
_V2_DOWN_RIGHT_FACING_ANGLE_LABEL = 'v2-down-right-facing-angles'
_V2_UP_RIGHT_FACING_ANGLE_LABEL = 'v2-up-right-facing-angles'
_V2_UP_LEFT_FACING_ANGLE_LABEL = 'v2-up-left-facing-angles'

def _v2_long_vertical_lines(v1_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    long_v_lines = np.zeros((_V1_SHORT_VERTICAL_LINE_N_COLS,), dtype=bool)
    vertical_lines = v1_out[_V1_SHORT_VERTICAL_LINE_LABEL]

    for i in range(_V2_LONG_VERTICAL_LINE_N_COLS):
        long_v_lines[i] = vertical_lines[0][i] and vertical_lines[_V1_SHORT_VERTICAL_LINE_N_ROWS - 1][i]

    return long_v_lines

def _v2_angles(v1_out: dict[str, NDArray[np.bool_]], h_offset, v_offset) -> NDArray[np.bool_]:
    angles = np.zeros((_V2_ANGLE_N_ROWS, _V2_ANGLE_N_COLS), dtype=bool)

    horizontal_lines = v1_out[_V1_SHORT_HORIZONTAL_LINE_LABEL]
    vertical_lines = v1_out[_V1_SHORT_VERTICAL_LINE_LABEL]

    for i in range(_V2_ANGLE_N_ROWS):
        i_offset = (_V1_SHORT_LINE_LENGTH - 1) * i
        for j in range(_V2_ANGLE_N_COLS):
            angles[i][j] = horizontal_lines[h_offset + i_offset][j] and vertical_lines[i_offset][j + v_offset]
        
    return angles

def _v2_down_left_facing_angles(v1_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    return _v2_angles(v1_out, h_offset=0, v_offset=_V1_SHORT_LINE_LENGTH - 1)

def _v2_down_right_facing_angles(v1_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    return _v2_angles(v1_out, h_offset=0, v_offset=0)

def _v2_up_right_facing_angles(v1_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    return _v2_angles(v1_out, h_offset=_V1_SHORT_LINE_LENGTH - 1, v_offset=0)

def _v2_up_left_facing_angles(v1_out: dict[str, NDArray[np.bool_]]) -> NDArray[np.bool_]:
    return _v2_angles(v1_out, h_offset=_V1_SHORT_LINE_LENGTH - 1, v_offset=_V1_SHORT_LINE_LENGTH - 1)

def v2_layer(v1_out: dict[str, NDArray[np.bool_]]) -> dict[str, NDArray[np.bool_]]:
    return {
        _V2_LONG_VERTICAL_LINE_LABEL: _v2_long_vertical_lines(v1_out),
        _V2_DOWN_LEFT_FACING_ANGLE_LABEL: _v2_down_left_facing_angles(v1_out),
        _V2_DOWN_RIGHT_FACING_ANGLE_LABEL: _v2_down_right_facing_angles(v1_out),
        _V2_UP_RIGHT_FACING_ANGLE_LABEL: _v2_up_right_facing_angles(v1_out),
        _V2_UP_LEFT_FACING_ANGLE_LABEL: _v2_up_left_facing_angles(v1_out)
    }