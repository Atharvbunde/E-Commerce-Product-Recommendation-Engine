def jaccard_similarity(tags_a, tags_b):
    """Return similarity between two comma-separated tag strings."""
    set_a = set(tags_a.lower().split(","))
    set_b = set(tags_b.lower().split(","))
    if not set_a or not set_b:
        return 0
    return len(set_a & set_b) / len(set_a | set_b)
