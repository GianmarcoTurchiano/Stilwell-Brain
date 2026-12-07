import numpy as np
from numpy.typing import NDArray

_V1_SHORT_HORIZONTAL_LINE_N_ROWS = 5
_V1_SHORT_HORIZONTAL_LINE_N_COLS = 3

_V1_SHORT_VERTICAL_LINE_N_ROWS = 3
_V1_SHORT_VERTICAL_LINE_N_COLS = 5

_V1_SHORT_LINE_LENGTH = 3

_V1_SHORT_HORIZONTAL_LINE_LABEL = 'v1-short-horizontal-lines'
_V1_SHORT_VERTICAL_LINE_LABEL = 'v1-short-vertical-lines'

def _v1_is_short_line(rt_out: NDArray[np.bool_], row_idx: int, col_idx: int) -> bool:
    row = rt_out[row_idx]

    for i in range(col_idx, col_idx+_V1_SHORT_LINE_LENGTH):
        if not row[i]:
            return False

    return True

def _v1_short_lines(rt_out: NDArray[np.bool_], n_rows: int, n_cols: int) -> NDArray[np.bool_]:
    short_horizontal_lines = np.zeros((n_rows, n_cols), dtype=bool)

    for i in range(n_rows):
        for j in range(n_cols):
            short_horizontal_lines[i][j] = _v1_is_short_line(rt_out, i, j)

    return short_horizontal_lines

def _v1_short_horizontal_lines(rt_out: NDArray[np.bool_]) -> NDArray[np.bool_]:
    return _v1_short_lines(rt_out, _V1_SHORT_HORIZONTAL_LINE_N_ROWS, _V1_SHORT_HORIZONTAL_LINE_N_COLS)

def _v1_short_vertical_lines(r_out: NDArray[np.bool_]) -> NDArray[np.bool_]:
    return _v1_short_lines(r_out.T, _V1_SHORT_VERTICAL_LINE_N_COLS, _V1_SHORT_VERTICAL_LINE_N_ROWS).T

def v1_layer(rt_out: NDArray[np.bool_]) -> dict[str, NDArray[np.bool_]]:
    return {
        _V1_SHORT_HORIZONTAL_LINE_LABEL: _v1_short_horizontal_lines(rt_out),
        _V1_SHORT_VERTICAL_LINE_LABEL: _v1_short_vertical_lines(rt_out)
    }
