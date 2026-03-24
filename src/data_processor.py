"""Data processing utilities for working with records."""


def filter_records(records, key, value):
    """Filter a list of dictionaries by a key-value pair.

    Args:
        records: List of dictionaries.
        key: The key to filter on.
        value: The value to match.

    Returns:
        Filtered list of dictionaries.
    """
    return [record for record in records if record.get(key) == value]


def sort_records(records, key, reverse=False):
    """Sort a list of dictionaries by a key.

    Args:
        records: List of dictionaries.
        key: The key to sort by.
        reverse: Whether to sort in descending order.

    Returns:
        Sorted list of dictionaries.
    """
    return sorted(records, key=lambda x: x.get(key, ""), reverse=reverse)


def group_by(records, key):
    """Group a list of dictionaries by a key.

    Args:
        records: List of dictionaries.
        key: The key to group by.

    Returns:
        Dictionary mapping key values to lists of records.
    """
    groups = {}
    for record in records:
        group_key = record.get(key)
        if group_key not in groups:
            groups[group_key] = []
        groups[group_key].append(record)
    return groups


def compute_stats(numbers):
    """Compute basic statistics for a list of numbers.

    Args:
        numbers: List of numbers.

    Returns:
        Dictionary with min, max, mean, and count.

    BUG: Does not handle empty lists.
    """
    return {
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
        "count": len(numbers),
        "sum": sum(numbers),
    }


def flatten(nested_list):
    """Flatten a nested list into a single list.

    Args:
        nested_list: A list that may contain nested lists.

    Returns:
        A flat list.
    """
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def merge_dicts(dict1, dict2):
    """Merge two dictionaries. Values from dict2 override dict1.

    Args:
        dict1: First dictionary.
        dict2: Second dictionary.

    Returns:
        Merged dictionary.
    """
    result = dict1.copy()
    result.update(dict2)
    return result
