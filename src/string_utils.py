"""String utility functions with some edge case issues."""


def reverse_string(s):
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def capitalize_words(s):
    """Capitalize the first letter of each word.

    BUG: Does not handle empty strings or strings with extra spaces well.
    """
    words = s.split(" ")
    return " ".join(word.capitalize() for word in words)


def is_palindrome(s):
    """Check if a string is a palindrome (case-insensitive)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def truncate(s, max_length, suffix="..."):
    """Truncate a string to a maximum length with a suffix.

    BUG: Does not handle the case where max_length is less than
    the length of the suffix.
    """
    if len(s) <= max_length:
        return s
    return s[:max_length - len(suffix)] + suffix


def count_vowels(s):
    """Count the number of vowels in a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)


def snake_to_camel(s):
    """Convert a snake_case string to camelCase."""
    components = s.split("_")
    return components[0] + "".join(x.title() for x in components[1:])
