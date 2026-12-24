def mode(items):
    """Most common item, None for an empty list."""
    if not items:
        return None
    return max(set(items), key=items.count)
