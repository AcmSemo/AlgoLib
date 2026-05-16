"""
Trie (Prefix Tree) Data Structure Implementation

A Trie is a tree-like data structure used to efficiently store and retrieve
keys in a dataset of strings. It supports insertion, search, and deletion
operations.
"""


class TrieNode:
    """Represents a single node in the Trie."""

    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """
    Trie (Prefix Tree) implementation with insert, search, and delete operations.

    Usage:
        >>> trie = Trie()
        >>> trie.insert("hello")
        >>> trie.search("hello")
        True
        >>> trie.search("hell")
        False
        >>> trie.starts_with("hell")
        True
        >>> trie.delete("hello")
        True
        >>> trie.search("hello")
        False
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """
        Insert a word into the Trie.

        Args:
            word: The string to insert into the Trie.
        """
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        """
        Search for a complete word in the Trie.

        Args:
            word: The string to search for.

        Returns:
            True if the word exists in the Trie, False otherwise.
        """
        node = self._find_node(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        """
        Check if any word in the Trie starts with the given prefix.

        Args:
            prefix: The prefix string to check.

        Returns:
            True if there is any word in the Trie that starts with the prefix,
            False otherwise.
        """
        return self._find_node(prefix) is not None

    def delete(self, word: str) -> bool:
        """
        Delete a word from the Trie.

        Args:
            word: The string to delete from the Trie.

        Returns:
            True if the word was found and deleted, False if the word was not
            found in the Trie.
        """
        if not word:
            return False

        def _delete_helper(node: TrieNode, word: str, depth: int) -> bool:
            if depth == len(word):
                if not node.is_end_of_word:
                    return False
                node.is_end_of_word = False
                return len(node.children) == 0

            char = word[depth]
            if char not in node.children:
                return False

            should_delete_child = _delete_helper(node.children[char], word, depth + 1)

            if should_delete_child:
                del node.children[char]
                return len(node.children) == 0 and not node.is_end_of_word

            return False

        return not _delete_helper(self.root, word, 0) or not self.search(word)

    def _find_node(self, prefix: str):
        """
        Traverse the Trie following the characters of the given prefix and
        return the corresponding node, or None if the path does not exist.

        Args:
            prefix: The string path to traverse.

        Returns:
            The TrieNode at the end of the prefix path, or None if not found.
        """
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
