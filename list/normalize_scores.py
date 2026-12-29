from collections.abc import Sequence

"""
normalize function to understand what normalization means and how to scale
Learning point:
1. min , max list
2. normalization, scaling
3. list comprehension
4. type hint
5. default function argument
"""
def normalize_scores(
    scores: Sequence[float],
    range_min: float = 0.0,
    range_max: float = 100.0,
) -> list[float]:
    if not scores:
        return []

    min_val, max_val = min(scores), max(scores)
    spread = max_val - min_val

    if spread == 0:
        return [float(range_min) for _ in scores]

    target_range = range_max - range_min
    return [
        range_min + ((score - min_val) / spread) * target_range
        for score in scores
    ]


raw_scores: list[int] = [10, 20, 100, 300]
normalized_scores: list[float] = normalize_scores(raw_scores)
print(normalized_scores)
