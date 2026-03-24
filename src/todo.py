"""A simple TODO list manager for testing Devin's capabilities."""


class TodoItem:
    """Represents a single TODO item."""

    def __init__(self, title, description="", priority="medium"):
        if not title:
            raise ValueError("Title cannot be empty")
        if priority not in ("low", "medium", "high"):
            raise ValueError("Priority must be low, medium, or high")
        self.title = title
        self.description = description
        self.priority = priority
        self.completed = False

    def complete(self):
        """Mark the item as completed."""
        self.completed = True

    def to_dict(self):
        """Convert the item to a dictionary."""
        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "completed": self.completed,
        }

    def __repr__(self):
        status = "done" if self.completed else "pending"
        return f"TodoItem({self.title!r}, {status}, {self.priority})"


class TodoList:
    """Manages a collection of TODO items."""

    def __init__(self):
        self.items = []

    def add(self, title, description="", priority="medium"):
        """Add a new TODO item."""
        item = TodoItem(title, description, priority)
        self.items.append(item)
        return item

    def remove(self, title):
        """Remove a TODO item by title."""
        for i, item in enumerate(self.items):
            if item.title == title:
                return self.items.pop(i)
        raise KeyError(f"Item not found: {title}")

    def complete(self, title):
        """Mark a TODO item as completed by title."""
        for item in self.items:
            if item.title == title:
                item.complete()
                return item
        raise KeyError(f"Item not found: {title}")

    def get_pending(self):
        """Get all pending (not completed) items."""
        return [item for item in self.items if not item.completed]

    def get_completed(self):
        """Get all completed items."""
        return [item for item in self.items if item.completed]

    def get_by_priority(self, priority):
        """Get items filtered by priority."""
        return [item for item in self.items if item.priority == priority]

    def count(self):
        """Return total number of items."""
        return len(self.items)

    def summary(self):
        """Return a summary of the TODO list."""
        total = len(self.items)
        completed = len(self.get_completed())
        pending = total - completed
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
        }
