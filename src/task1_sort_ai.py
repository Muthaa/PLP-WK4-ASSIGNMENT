"""Task 1 — 'AI-suggested' implementation using operator.itemgetter.

Assumption: A code-completion tool (e.g., Copilot) might suggest itemgetter for slight speed gains
and more idiomatic sorting of dictionaries by key.
"""
from typing import List, Dict, Any
from operator import itemgetter

def sort_dicts(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    return sorted(data, key=itemgetter(key), reverse=reverse)


if __name__ == "__main__":
    sample = [
        {"name": "alpha", "score": 88},
        {"name": "beta", "score": 92},
        {"name": "gamma", "score": 75},
    ]
    print(sort_dicts(sample, "score"))
