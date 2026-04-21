
"""Trie (prefix tree) implementation.

Provides insertion, search, and deletion of words. Useful for prefix queries,
autocomplete, and dictionary-like functionalities.
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """Insert a word into the trie."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        """Return True if the word exists in the trie."""
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def _delete(self, node: TrieNode, word: str, depth: int) -> bool:
        if depth == len(word):
            if not node.is_end_of_word:
                return False
            node.is_end_of_word = False
            return len(node.children) == 0
        char = word[depth]
        child = node.children.get(char)
        if not child:
            return False
        should_prune = self._delete(child, word, depth + 1)
        if should_prune:
            del node.children[char]
            return not node.is_end_of_word and len(node.children) == 0
        return False

    def delete(self, word: str) -> None:
        """Delete a word from the trie if it exists."""
        self._delete(self.root, word, 0)
