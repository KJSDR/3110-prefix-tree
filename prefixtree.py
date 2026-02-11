#!python3

from prefixtreenode import PrefixTreeNode


class PrefixTree:
    """PrefixTree: A multi-way prefix tree that stores strings with efficient
    methods to insert a string into the tree, check if it contains a matching
    string, and retrieve all strings that start with a given prefix string.
    Time complexity of these methods depends only on the number of strings
    retrieved and their maximum length (size and height of subtree searched),
    but is independent of the number of strings stored in the prefix tree, as
    its height depends only on the length of the longest string stored in it.
    This makes a prefix tree effective for spell-checking and autocompletion.
    Each string is stored as a sequence of characters along a path from the
    tree's root node to a terminal node that marks the end of the string."""

    # Constant for the start character stored in the prefix tree's root node
    START_CHARACTER = ''

    def __init__(self, strings=None):
        """Initialize this prefix tree and insert the given strings, if any."""
        # Create a new root node with the start character
        self.root = PrefixTreeNode(PrefixTree.START_CHARACTER)
        # Count the number of strings inserted into the tree
        self.size = 0
        # Insert each string, if any were given
        if strings is not None:
            for string in strings:
                self.insert(string)

    def __repr__(self):
        """Return a string representation of this prefix tree."""
        return f'PrefixTree({self.strings()!r})'

    def is_empty(self):
        """Return True if this prefix tree is empty (contains no strings).
        Time complexity: O(1) - constant time property access."""
        return self.size == 0

    def contains(self, string):
        """Return True if this prefix tree contains the given string.
        Time complexity: O(n*c) where n is the length of string and c is the 
        number of children per node (alphabet size). With dict-based children, 
        this becomes O(n)."""
        node, depth = self._find_node(string)
        # String is contained if we matched all characters and node is terminal
        return depth == len(string) and node.is_terminal()

    def insert(self, string):
        """Insert the given string into this prefix tree.
        Time complexity: O(n*c) where n is the length of string and c is the 
        number of children per node. With dict-based children, this becomes O(n).
        Space complexity: O(n) to create new nodes for characters not yet in tree."""
        node = self.root
        # Traverse/create nodes for each character in string
        for character in string:
            if not node.has_child(character):
                # Create new child node for this character
                new_node = PrefixTreeNode(character)
                node.add_child(character, new_node)
            # Move to child node
            node = node.get_child(character)
        
        # Mark the final node as terminal if not already
        if not node.is_terminal():
            node.terminal = True
            self.size += 1

    def _find_node(self, string):
        """Return a pair containing the deepest node in this prefix tree that
        matches the longest prefix of the given string and the node's depth.
        The depth returned is equal to the number of prefix characters matched.
        Search is done iteratively with a loop starting from the root node.
        Time complexity: O(n*c) where n is the length of string and c is the 
        number of children per node. With dict-based children, this becomes O(n)."""
        # Match the empty string
        if len(string) == 0:
            return self.root, 0
        # Start with the root node
        node = self.root
        depth = 0
        
        # Traverse the tree following the characters in string
        for character in string:
            if node.has_child(character):
                # Move to child node and increment depth
                node = node.get_child(character)
                depth += 1
            else:
                # Cannot go further, return current node and depth
                break
        
        return node, depth

    def complete(self, prefix):
        """Return a list of all strings stored in this prefix tree that start
        with the given prefix string.
        Time complexity: O(p*c + m*l) where p is the length of prefix, c is the 
        number of children per node, m is the number of strings matching the prefix, 
        and l is the average length of matching strings. With dict-based children, 
        this becomes O(p + m*l)."""
        # Create a list of completions in prefix tree
        completions = []
        
        # Find the node that matches the prefix
        node, depth = self._find_node(prefix)
        
        # If we matched the entire prefix, traverse from that node
        if depth == len(prefix):
            # Define visit function to collect terminal strings
            def visit(node, string):
                if node.is_terminal():
                    completions.append(string)
            
            # Traverse from the prefix node to find all completions
            self._traverse(node, prefix, visit)
        
        return completions

    def strings(self):
        """Return a list of all strings stored in this prefix tree.
        Time complexity: O(n*l) where n is the number of strings in the tree 
        and l is the average length of the strings. This traverses the entire tree."""
        # Create a list of all strings in prefix tree
        all_strings = []
        
        # Define visit function to collect terminal strings
        def visit(node, string):
            if node.is_terminal():
                all_strings.append(string)
        
        # Traverse entire tree starting from root with empty prefix
        self._traverse(self.root, '', visit)
        
        return all_strings

    def _traverse(self, node, prefix, visit):
        """Traverse this prefix tree with recursive depth-first traversal.
        Start at the given node with the given prefix representing its path in
        this prefix tree and visit each node with the given visit function.
        Time complexity: O(n) where n is the number of nodes in the subtree 
        rooted at the given node. Each node is visited exactly once."""
        # Visit the current node
        visit(node, prefix)
        
        # Recursively traverse each child node
        for child in node.children:
            # Create new prefix by appending child's character
            child_prefix = prefix + child.character
            # Recursively traverse the child
            self._traverse(child, child_prefix, visit)


def create_prefix_tree(strings):
    print(f'strings: {strings}')

    tree = PrefixTree()
    print(f'\ntree: {tree}')
    print(f'root: {tree.root}')
    print(f'strings: {tree.strings()}')

    print('\nInserting strings:')
    for string in strings:
        tree.insert(string)
        print(f'insert({string!r}), size: {tree.size}')

    print(f'\ntree: {tree}')
    print(f'root: {tree.root}')

    print('\nSearching for strings in tree:')
    for string in sorted(set(strings)):
        result = tree.contains(string)
        print(f'contains({string!r}): {result}')

    print('\nSearching for strings not in tree:')
    prefixes = sorted(set(string[:len(string)//2] for string in strings))
    for prefix in prefixes:
        if len(prefix) == 0 or prefix in strings:
            continue
        result = tree.contains(prefix)
        print(f'contains({prefix!r}): {result}')

    print('\nCompleting prefixes in tree:')
    for prefix in prefixes:
        completions = tree.complete(prefix)
        print(f'complete({prefix!r}): {completions}')

    print('\nRetrieving all strings:')
    retrieved_strings = tree.strings()
    print(f'strings: {retrieved_strings}')
    matches = set(retrieved_strings) == set(strings)
    print(f'matches? {matches}')


def main():
    # Simpe test case of string with partial substring overlaps
    strings = ['ABC', 'ABD', 'A', 'XYZ']
    create_prefix_tree(strings)

    # Create a dictionary of tongue-twisters with similar words to test with
    tongue_twisters = {
        'Seashells': 'Shelly sells seashells by the sea shore'.split(),
        # 'Peppers': 'Peter Piper picked a peck of pickled peppers'.split(),
        # 'Woodchuck': ('How much wood would a wood chuck chuck'
        #                ' if a wood chuck could chuck wood').split()
    }
    # Create a prefix tree with the similar words in each tongue-twister
    for name, strings in tongue_twisters.items():
        print(f'{name} tongue-twister:')
        create_prefix_tree(strings)
        if len(tongue_twisters) > 1:
            print('\n' + '='*80 + '\n')


if __name__ == '__main__':
    main()