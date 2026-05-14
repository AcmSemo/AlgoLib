"""
Trie (Prefix Tree) Data Structure Implementation

A Trie is a tree-like data structure used to efficiently store and retrieve
keys in a dataset of strings. It supports insertion, search, and deletion
operations with time complexity proportional to the length of the key.
"""


class TrieNode:
    """Represents a single node in the Trie."""

    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """
    Trie (Prefix Tree) implementation supporting insertion, search, and deletion.

    Methods:
        insert(word): Insert a word into the Trie.
        search(word): Search for a word in the Trie. Returns True if found.
        starts_with(prefix): Check if any word in the Trie starts with the given prefix.
        delete(word): Delete a word from the Trie. Returns True if the word was found and deleted.
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """Insert a word into the Trie."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        """Search for a complete word in the Trie. Returns True if the word exists."""
        node = self._find_node(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        """Check if any word in the Trie starts with the given prefix."""
        return self._find_node(prefix) is not None

    def delete(self, word: str) -> bool:
        """
        Delete a word from the Trie.
        Returns True if the word was found and deleted, False otherwise.
        """
        if not word:
            return False

        nodes = []
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            nodes.append((node, char))
            node = node.children[char]

        if not node.is_end_of_word:
            return False

        node.is_end_of_word = False

        # Remove nodes that are no longer needed (no children and not end of another word)
        for parent, char in reversed(nodes):
            child = parent.children[char]
            if not child.children and not child.is_end_of_word:
                del parent.children[char]
            else:
                break

        return True

    def _find_node(self, prefix: str):
        """Helper method to find the node corresponding to a given prefix."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def __contains__(self, word: str) -> bool:
        """Enable 'in' operator for searching words in the Trie."""
        return self.search(word)

    def __len__(self) -> int:
        """Return the total number of words stored in the Trie."""
        return self._count_words(self.root)

    def _count_words(self, node: TrieNode) -> int:
        """Recursively count the number of words in the Trie."""
        count = 1 if node.is_end_of_word else 0
        for child in node.children.values():
            count += self._count_words(child)
        return count

    def list_words(self) -> list:
        """Return a list of all words stored in the Trie."""
        words = []
        self._collect_words(self.root, "", words)
        return words

    def _collect_words(self, node: TrieNode, prefix: str, words: list) -> None:
        """Recursively collect all words from the Trie."""
        if node.is_end_of_word:
            words.append(prefix)
        for char, child in node.children.items():
            self._collect_words(child, prefix + char, words)
