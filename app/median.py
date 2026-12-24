def median(items):
    """Median of the items, 0 for an empty list."""
    s = sorted(items)
    if not s:
        return 0
    return s[len(s) // 2]
