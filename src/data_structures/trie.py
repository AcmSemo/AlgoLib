"""
Trie (Prefix Tree) Data Structure Implementation

A Trie is a tree-like data structure used to efficiently store and retrieve
keys in a dataset of strings. It supports insertion, search, and deletion
operations with optimal time complexity proportional to the length of the key.
"""


class TrieNode:
    """Represents a single node in the Trie."""

    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """
    Trie (Prefix Tree) implementation supporting insertion, search, and deletion.

    Time Complexity:
        - Insert: O(m) where m is the length of the word
        - Search: O(m) where m is the length of the word
        - Delete: O(m) where m is the length of the word

    Space Complexity: O(ALPHABET_SIZE * m * n) where n is the number of words
    """

    def __init__(self):
        """Initialize an empty Trie with a root node."""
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
            True if any word starts with the prefix, False otherwise.
        """
        return self._find_node(prefix) is not None

    def delete(self, word: str) -> bool:
        """
        Delete a word from the Trie.

        Args:
            word: The string to delete from the Trie.

        Returns:
            True if the word was found and deleted, False if the word was not found.
        """
        if not word:
            return False

        def _delete_helper(node: TrieNode, word: str, depth: int) -> bool:
            """Recursive helper to delete a word from the Trie."""
            if depth == len(word):
                # End of word reached
                if not node.is_end_of_word:
                    return False  # Word not found
                node.is_end_of_word = False
                # Return True if current node has no children (can be deleted)
                return len(node.children) == 0

            char = word[depth]
            if char not in node.children:
                return False  # Word not found

            should_delete_child = _delete_helper(node.children[char], word, depth + 1)

            if should_delete_child:
                del node.children[char]
                # Return True if current node can also be deleted
                # (i.e., it's not end of another word and has no other children)
                return len(node.children) == 0 and not node.is_end_of_word

            return False

        return _delete_helper(self.root, word, 0)

    def _find_node(self, prefix: str) -> TrieNode | None:
        """
        Find the node corresponding to the last character of the prefix.

        Args:
            prefix: The prefix string to traverse.

        Returns:
            The TrieNode at the end of the prefix, or None if prefix not found.
        """
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def list_words(self) -> list[str]:
        """
        List all words stored in the Trie.

        Returns:
            A list of all words in the Trie.
        """
        words = []

        def _dfs(node: TrieNode, current_word: str) -> None:
            if node.is_end_of_word:
                words.append(current_word)
            for char, child in node.children.items():
                _dfs(child, current_word + char)

        _dfs(self.root, "")
        return words

    def __contains__(self, word: str) -> bool:
        """Support for 'in' operator: word in trie."""
        return self.search(word)

    def __len__(self) -> int:
        """Return the number of words stored in the Trie."""
        return len(self.list_words())

    def __repr__(self) -> str:
        return f"Trie(words={self.list_words()})"


if __name__ == "__main__":
    # Example usage
    trie = Trie()

    # Insert words
    trie.insert("apple")
    trie.insert("app")
    trie.insert("application")
    trie.insert("banana")

    # Search
    print(trie.search("apple"))       # True
    print(trie.search("app"))         # True
    print(trie.search("appl"))        # False (prefix, not complete word)

    # Prefix search
    print(trie.starts_with("app"))    # True
    print(trie.starts_with("ban"))    # True
    print(trie.starts_with("cat"))    # False

    # Delete
    print(trie.delete("app"))         # True
    print(trie.search("app"))         # False
    print(trie.search("apple"))       # True (still exists)

    # List all words
    print(trie.list_words())          # ["apple", "application", "banana"]

    # Using 'in' operator
    print("apple" in trie)            # True
    print("app" in trie)              # False

    # Length
    print(len(trie))                  # 3
