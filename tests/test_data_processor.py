"""Tests for data processing utilities."""

import pytest
from src.data_processor import (
    filter_records,
    sort_records,
    group_by,
    compute_stats,
    flatten,
    merge_dicts,
)


@pytest.fixture
def sample_records():
    return [
        {"name": "Alice", "age": 30, "city": "Beijing"},
        {"name": "Bob", "age": 25, "city": "Shanghai"},
        {"name": "Charlie", "age": 35, "city": "Beijing"},
        {"name": "Diana", "age": 28, "city": "Shenzhen"},
    ]


class TestFilterRecords:
    def test_filter_by_city(self, sample_records):
        result = filter_records(sample_records, "city", "Beijing")
        assert len(result) == 2
        assert all(r["city"] == "Beijing" for r in result)

    def test_filter_no_match(self, sample_records):
        result = filter_records(sample_records, "city", "Guangzhou")
        assert len(result) == 0

    def test_filter_missing_key(self, sample_records):
        result = filter_records(sample_records, "email", "test@test.com")
        assert len(result) == 0


class TestSortRecords:
    def test_sort_by_age(self, sample_records):
        result = sort_records(sample_records, "age")
        assert result[0]["name"] == "Bob"
        assert result[-1]["name"] == "Charlie"

    def test_sort_descending(self, sample_records):
        result = sort_records(sample_records, "age", reverse=True)
        assert result[0]["name"] == "Charlie"


class TestGroupBy:
    def test_group_by_city(self, sample_records):
        result = group_by(sample_records, "city")
        assert len(result["Beijing"]) == 2
        assert len(result["Shanghai"]) == 1


class TestComputeStats:
    def test_basic_stats(self):
        result = compute_stats([1, 2, 3, 4, 5])
        assert result["min"] == 1
        assert result["max"] == 5
        assert result["mean"] == 3.0
        assert result["count"] == 5
        assert result["sum"] == 15

    def test_single_number(self):
        result = compute_stats([42])
        assert result["min"] == 42
        assert result["max"] == 42
        assert result["mean"] == 42.0


class TestFlatten:
    def test_flat_list(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_list(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_empty_list(self):
        assert flatten([]) == []


class TestMergeDicts:
    def test_basic_merge(self):
        result = merge_dicts({"a": 1}, {"b": 2})
        assert result == {"a": 1, "b": 2}

    def test_override(self):
        result = merge_dicts({"a": 1}, {"a": 2})
        assert result == {"a": 2}

    def test_empty_dicts(self):
        assert merge_dicts({}, {}) == {}
