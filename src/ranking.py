import heapq

def get_top_n(scored_items, n=5):
    """
    scored_items format: [(score, item), ...]
    Uses heap/priority queue to extract top N items.
    """
    heap = [(-score, item) for score, item in scored_items]
    heapq.heapify(heap)

    result = []
    for _ in range(min(n, len(heap))):
        score, item = heapq.heappop(heap)
        result.append((abs(score), item))
    return result
