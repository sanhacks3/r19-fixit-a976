def spread(items):
    """spread of the items, None for an empty list."""
    if not items:
        return None
    return max(items) - min(items)
