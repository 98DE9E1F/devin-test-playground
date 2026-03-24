"""Tests for the TODO list manager."""

import pytest
from src.todo import TodoItem, TodoList


class TestTodoItem:
    def test_create_item(self):
        item = TodoItem("Buy groceries")
        assert item.title == "Buy groceries"
        assert item.description == ""
        assert item.priority == "medium"
        assert item.completed is False

    def test_create_with_details(self):
        item = TodoItem("Fix bug", "Memory leak in parser", "high")
        assert item.title == "Fix bug"
        assert item.description == "Memory leak in parser"
        assert item.priority == "high"

    def test_empty_title_raises(self):
        with pytest.raises(ValueError):
            TodoItem("")

    def test_invalid_priority_raises(self):
        with pytest.raises(ValueError):
            TodoItem("Task", priority="urgent")

    def test_complete(self):
        item = TodoItem("Task")
        item.complete()
        assert item.completed is True

    def test_to_dict(self):
        item = TodoItem("Task", "Description", "high")
        d = item.to_dict()
        assert d["title"] == "Task"
        assert d["description"] == "Description"
        assert d["priority"] == "high"
        assert d["completed"] is False

    def test_repr(self):
        item = TodoItem("Task")
        assert "Task" in repr(item)
        assert "pending" in repr(item)


class TestTodoList:
    @pytest.fixture
    def todo_list(self):
        return TodoList()

    def test_add_item(self, todo_list):
        item = todo_list.add("Task 1")
        assert item.title == "Task 1"
        assert todo_list.count() == 1

    def test_remove_item(self, todo_list):
        todo_list.add("Task 1")
        removed = todo_list.remove("Task 1")
        assert removed.title == "Task 1"
        assert todo_list.count() == 0

    def test_remove_nonexistent_raises(self, todo_list):
        with pytest.raises(KeyError):
            todo_list.remove("Nonexistent")

    def test_complete_item(self, todo_list):
        todo_list.add("Task 1")
        item = todo_list.complete("Task 1")
        assert item.completed is True

    def test_complete_nonexistent_raises(self, todo_list):
        with pytest.raises(KeyError):
            todo_list.complete("Nonexistent")

    def test_get_pending(self, todo_list):
        todo_list.add("Task 1")
        todo_list.add("Task 2")
        todo_list.complete("Task 1")
        pending = todo_list.get_pending()
        assert len(pending) == 1
        assert pending[0].title == "Task 2"

    def test_get_completed(self, todo_list):
        todo_list.add("Task 1")
        todo_list.add("Task 2")
        todo_list.complete("Task 1")
        completed = todo_list.get_completed()
        assert len(completed) == 1
        assert completed[0].title == "Task 1"

    def test_get_by_priority(self, todo_list):
        todo_list.add("Low task", priority="low")
        todo_list.add("High task", priority="high")
        todo_list.add("Medium task")
        high = todo_list.get_by_priority("high")
        assert len(high) == 1
        assert high[0].title == "High task"

    def test_summary(self, todo_list):
        todo_list.add("Task 1")
        todo_list.add("Task 2")
        todo_list.add("Task 3")
        todo_list.complete("Task 1")
        s = todo_list.summary()
        assert s["total"] == 3
        assert s["completed"] == 1
        assert s["pending"] == 2
