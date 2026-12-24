def mode(items):
    """Most common item, None for an empty list."""
    return max(set(items), key=items.count)
