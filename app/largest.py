def largest(items):
    """largest of the items, None for an empty list."""
    ordered = sorted(items)
    if not ordered:
        return None
    return ordered[-1]
