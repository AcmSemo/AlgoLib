class TrieNode:
    """A node in the Trie data structure."""

    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """Trie (Prefix Tree) data structure implementation.

    Supports insertion, search, and deletion of strings.
    Each node stores a dictionary of children and a flag
    indicating whether it marks the end of a word.
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """Insert a word into the trie.

        Args:
            word: The string to insert into the trie.
        """
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        """Search for a word in the trie.

        Args:
            word: The string to search for.

        Returns:
            True if the word exists in the trie, False otherwise.
        """
        node = self._find_node(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        """Check if any word in the trie starts with the given prefix.

        Args:
            prefix: The prefix string to check.

        Returns:
            True if there is any word with the given prefix, False otherwise.
        """
        return self._find_node(prefix) is not None

    def delete(self, word: str) -> bool:
        """Delete a word from the trie.

        Args:
            word: The string to delete from the trie.

        Returns:
            True if the word was found and deleted, False if the word was not found.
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
        """Find the node corresponding to the end of the given prefix.

        Args:
            prefix: The string prefix to traverse.

        Returns:
            The TrieNode at the end of the prefix path, or None if not found.
        """
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
