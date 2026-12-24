def total(items):
    """Sum of the items, 0 for an empty list."""
    return sum(items)


def average(items):
    """Average of the items, 0 for an empty list."""
    if not items:
        return 0
    return total(items) / len(items)
