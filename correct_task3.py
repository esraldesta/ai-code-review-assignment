import math

def average_valid_measurements(values):
    """
    Compute the average of valid numeric measurements.

    A measurement is considered valid if:
    - It is not None
    - It can be converted to a float
    - It is a finite number (not NaN, +inf, or -inf)

    Parameters:
        values (iterable): A list or iterable of numeric values, strings, or None.

    Returns:
        float: The average of valid measurements, or 0.0 if no valid values exist.
    """
    total = 0.0
    count = 0

    for v in values:
        if v is None:
            continue

        try:
            value = float(v)
        except (TypeError, ValueError):
            continue

        if not math.isfinite(value):  # filters NaN, +inf, -inf
            continue

        total += value
        count += 1

    return total / count if count else 0.0
