"""Task 1 — Manual implementation: sort list of dicts by a given key."""

from typing import List, Dict, Any

def sort_dicts(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """Sorts a list of dictionaries by the specified key.

    Args:
        data: List of dictionaries to sort.
        key: Dictionary key to sort by (must exist in all dicts).
        reverse: Sort descending if True, ascending otherwise.

    Returns:
        A new sorted list of dictionaries.
    """
    # Straightforward Pythonic approach using a lambda key function.
    # Pros: explicit and readable. Cons: slightly slower than itemgetter in tight loops.
    return sorted(data, key=lambda x: x[key], reverse=reverse)


if __name__ == "__main__":
    sample = [
        {"name": "alpha", "score": 88},
        {"name": "beta", "score": 92},
        {"name": "gamma", "score": 75},
    ]
    print(sort_dicts(sample, "score"))
