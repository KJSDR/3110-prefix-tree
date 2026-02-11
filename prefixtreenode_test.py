#!/usr/bin/env python3

from prefixtree import PrefixTree
import unittest


class PrefixTreeTest(unittest.TestCase):

    def test_init_with_strings(self):
        """Test initializing prefix tree with a list of strings."""
        strings = ['apple', 'app', 'application']
        tree = PrefixTree(strings)
        assert tree.size == 3
        assert tree.contains('apple') is True
        assert tree.contains('app') is True
        assert tree.contains('application') is True

    def test_insert_and_contains(self):
        """Test inserting strings and checking if they are contained."""
        tree = PrefixTree()
        tree.insert('cat')
        tree.insert('dog')
        tree.insert('bird')
        assert tree.size == 3
        assert tree.contains('cat') is True
        assert tree.contains('dog') is True
        assert tree.contains('bird') is True
        assert tree.contains('fish') is False

    def test_insert_duplicate_strings(self):
        """Test that inserting duplicate strings doesn't increase size."""
        tree = PrefixTree()
        tree.insert('test')
        assert tree.size == 1
        tree.insert('test')
        assert tree.size == 1  # Size should not increase

    def test_contains_prefix_not_terminal(self):
        """Test that prefixes that aren't complete strings return False."""
        tree = PrefixTree(['apple', 'application'])
        assert tree.contains('app') is False  # Prefix exists but not a complete string
        tree.insert('app')  # Now insert it
        assert tree.contains('app') is True

    def test_complete_with_matching_prefix(self):
        """Test complete returns all strings with matching prefix."""
        tree = PrefixTree(['apple', 'app', 'application', 'banana'])
        completions = tree.complete('app')
        assert len(completions) == 3
        assert 'apple' in completions
        assert 'app' in completions
        assert 'application' in completions
        assert 'banana' not in completions

    def test_complete_with_no_matches(self):
        """Test complete returns empty list when prefix has no matches."""
        tree = PrefixTree(['apple', 'banana'])
        completions = tree.complete('xyz')
        assert completions == []

    def test_complete_empty_prefix(self):
        """Test complete with empty prefix returns all strings."""
        strings = ['apple', 'banana', 'cherry']
        tree = PrefixTree(strings)
        completions = tree.complete('')
        assert len(completions) == 3
        assert set(completions) == set(strings)

    def test_strings_returns_all(self):
        """Test strings returns all inserted strings."""
        strings = ['dog', 'cat', 'bird', 'fish']
        tree = PrefixTree(strings)
        result = tree.strings()
        assert len(result) == 4
        assert set(result) == set(strings)


if __name__ == '__main__':
    unittest.main()