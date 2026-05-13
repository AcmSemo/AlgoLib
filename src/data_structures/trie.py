class TrieNode:
    """A node in the Trie data structure."""

    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """Trie (Prefix Tree) data structure implementation.

    Supports insertion, search, and deletion of strings.
    Each node stores a dictionary of child characters and
    a flag indicating whether the node marks the end of a word.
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
            True if there is any word in the trie that starts with the prefix,
            False otherwise.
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

        return self._delete_helper(self.root, word, 0)

    def _find_node(self, prefix: str):
        """Find the node corresponding to the last character of the prefix.

        Args:
            prefix: The string prefix to traverse.

        Returns:
            The TrieNode at the end of the prefix path, or None if the path
            does not exist.
        """
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def _delete_helper(self, node: TrieNode, word: str, index: int) -> bool:
        """Recursively delete a word from the trie.

        Args:
            node: The current TrieNode being processed.
            word: The word to delete.
            index: The current character index in the word.

        Returns:
            True if the node should be pruned (has no children and is not
            end of another word), False otherwise.
        """
        if index == len(word):
            if not node.is_end_of_word:
                return False
            node.is_end_of_word = False
            return len(node.children) == 0

        char = word[index]
        if char not in node.children:
            return False

        should_prune = self._delete_helper(node.children[char], word, index + 1)
        if should_prune:
            del node.children[char]
            return len(node.children) == 0 and not node.is_end_of_word

        return False
