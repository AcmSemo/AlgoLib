"""
Trie (Prefix Tree) Data Structure Implementation

A Trie is a tree-like data structure used to efficiently store and retrieve
keys in a dataset of strings. It is commonly used for autocomplete systems,
spell checking, and IP routing tables.

Time Complexity:
- Insert: O(m) where m is the length of the word
- Search: O(m) where m is the length of the word
- Delete: O(m) where m is the length of the word

Space Complexity: O(ALPHABET_SIZE * m * n) where n is the number of words
"""


class TrieNode:
    """Represents a single node in the Trie."""

    def __init__(self):
        self.children = {}  # Mapping from character to TrieNode
        self.is_end_of_word = False  # Marks the end of a complete word

    def has_children(self):
        """Check if the node has any child nodes."""
        return len(self.children) > 0


class Trie:
    """
    Trie (Prefix Tree) implementation supporting insertion, search, and deletion.

    Example:
        >>> trie = Trie()
        >>> trie.insert("apple")
        >>> trie.search("apple")
        True
        >>> trie.search("app")
        False
        >>> trie.starts_with("app")
        True
        >>> trie.insert("app")
        >>> trie.search("app")
        True
        >>> trie.delete("apple")
        True
        >>> trie.search("apple")
        False
        >>> trie.search("app")
        True
    """

    def __init__(self):
        """Initialize an empty Trie with a root node."""
        self.root = TrieNode()
        self._word_count = 0

    def insert(self, word: str) -> None:
        """
        Insert a word into the Trie.

        Args:
            word: The string to insert into the Trie.

        Raises:
            ValueError: If word is an empty string.
        """
        if not word:
            raise ValueError("Cannot insert an empty string into the Trie.")

        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        if not node.is_end_of_word:
            self._word_count += 1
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
            True if there is any word with the given prefix, False otherwise.
        """
        return self._find_node(prefix) is not None

    def delete(self, word: str) -> bool:
        """
        Delete a word from the Trie.

        Args:
            word: The string to delete from the Trie.

        Returns:
            True if the word was found and deleted, False if the word was not found.

        Raises:
            ValueError: If word is an empty string.
        """
        if not word:
            raise ValueError("Cannot delete an empty string from the Trie.")

        return self._delete_helper(self.root, word, 0)

    def _delete_helper(self, node: TrieNode, word: str, index: int) -> bool:
        """
        Recursively delete a word from the Trie.

        Args:
            node: The current TrieNode being examined.
            word: The word to delete.
            index: The current character index in the word.

        Returns:
            True if the word was found and deleted, False otherwise.
        """
        if index == len(word):
            if not node.is_end_of_word:
                return False
            node.is_end_of_word = False
            self._word_count -= 1
            return True

        char = word[index]
        if char not in node.children:
            return False

        child_node = node.children[char]
        deleted = self._delete_helper(child_node, word, index + 1)

        if deleted:
            # Remove the child node if it's no longer needed
            if not child_node.is_end_of_word and not child_node.has_children():
                del node.children[char]

        return deleted

    def _find_node(self, prefix: str) -> TrieNode | None:
        """
        Find the node corresponding to the last character of the prefix.

        Args:
            prefix: The prefix string to traverse.

        Returns:
            The TrieNode at the end of the prefix path, or None if not found.
        """
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def get_words_with_prefix(self, prefix: str) -> list[str]:
        """
        Get all words in the Trie that start with the given prefix.

        Args:
            prefix: The prefix to search for.

        Returns:
            A list of all words that start with the prefix.
        """
        start_node = self._find_node(prefix)
        if start_node is None:
            return []

        words = []
        self._collect_words(start_node, prefix, words)
        return words

    def _collect_words(self, node: TrieNode, prefix: str, words: list[str]) -> None:
        """
        Recursively collect all words starting from the given node.

        Args:
            node: The current TrieNode.
            prefix: The current prefix string.
            words: The list to accumulate found words.
        """
        if node.is_end_of_word:
            words.append(prefix)

        for char, child_node in node.children.items():
            self._collect_words(child_node, prefix + char, words)

    def __len__(self) -> int:
        """Return the number of words stored in the Trie."""
        return self._word_count

    def __contains__(self, word: str) -> bool:
        """Check if a word is in the Trie using the 'in' operator."""
        return self.search(word)

    def __repr__(self) -> str:
        """Return a string representation of the Trie."""
        return f"Trie(words={self._word_count})"


if __name__ == "__main__":
    # Example usage
    trie = Trie()

    # Insert words
    trie.insert("apple")
    trie.insert("app")
    trie.insert("application")
    trie.insert("banana")
    trie.insert("band")

    print(f"Trie: {trie}")
    print(f"Number of words: {len(trie)}")

    # Search for words
    print(f"Search 'apple': {trie.search('apple')}")
    print(f"Search 'app': {trie.search('app')}")
    print(f"Search 'appl': {trie.search('appl')}")

    # Check prefixes
    print(f"Starts with 'app': {trie.starts_with('app')}")
    print(f"Starts with 'ban': {trie.starts_with('ban')}")
    print(f"Starts with 'xyz': {trie.starts_with('xyz')}")

    # Get words with prefix
    print(f"Words with prefix 'app': {trie.get_words_with_prefix('app')}")
    print(f"Words with prefix 'ban': {trie.get_words_with_prefix('ban')}")

    # Use 'in' operator
    print(f"'apple' in trie: {'apple' in trie}")
    print(f"'xyz' in trie: {'xyz' in trie}")

    # Delete words
    print(f"Delete 'apple': {trie.delete('apple')}")
    print(f"Search 'apple' after delete: {trie.search('apple')}")
    print(f"Search 'app' after deleting 'apple': {trie.search('app')}")
    print(f"Trie after deletion: {trie}")

    # Delete a word that is a prefix of another
    print(f"Delete 'app': {trie.delete('app')}")
    print(f"Search 'app' after delete: {trie.search('app')}")
    print(f"Search 'application' after deleting 'app': {trie.search('application')}")