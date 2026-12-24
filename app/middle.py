def middle(items):
    """middle of the items, None for an empty list."""
    if not items:
        return None
    return sorted(items)[len(items) // 2]
