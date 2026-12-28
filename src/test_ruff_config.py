"""Test file to verify Ruff linting configuration."""

# Import order test - stdlib should come before third-party
# Unused import (F401)

# Unused variable (F841)
unused_var = 42

# Comparison to True/False (E712)
if True == True:  # noqa: E712 - intentional for testing
    pass

# Type comparison (E731)
x = 1
if x == 1:  # Should be caught
    pass


# Unnecessary pass statement (E302)
def test_function():
    pass


# Blank line issues
def another_function():  # E201/E202 - extra spaces
    return None


# Deprecated syntax (UP)
x = {}  # Should use {} instead
y = []  # Should use [] instead
z = set()  # Should use set() - actually this is fine


# Typo or potential bug
if x == 1 and x == 2:  # B006 - always false
    print("unreachable")


# Long line (but E501 is ignored in config)
this_is_a_very_long_line_that_exceeds_one_hundred_characters_and_should_be_ignored_by_the_ruff_configuration = 1  # noqa: E501


def calculate_something(a, b):
    """Function to demonstrate error detection."""
    result = a + b
    return result
