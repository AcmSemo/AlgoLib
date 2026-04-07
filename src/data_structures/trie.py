# Trie data structure implementation in Python

class TrieNode:
    """Node in a Trie (prefix tree)."""

    __slots__ = ["children", "is_end"]

    def __init__(self):
        # Mapping from character to TrieNode
        self.children: dict[str, TrieNode] = {}
        # Indicates if a word ends at this node
        self.is_end: bool = False

    def __repr__(self) -> str:
        return f"TrieNode(end={self.is_end}, children={list(self.children.keys())})"


class Trie:
    """Trie (prefix tree) supporting insertion, search, and deletion of words."""

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """Insert a word into the trie.

        Args:
            word: The word to insert. Empty strings are ignored.
        """
        if not word:
            return
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        """Return True if the word exists in the trie.

        Args:
            word: The word to search for.
        """
        node = self._find_node(word)
        return bool(node and node.is_end)

    def starts_with(self, prefix: str) -> bool:
        """Return True if there is any word in the trie that starts with the given prefix."""
        return self._find_node(prefix) is not None

    def delete(self, word: str) -> bool:
        """Delete a word from the trie.

        Returns:
            True if the word was successfully deleted, False if the word was not found.
        """
        if not word:
            return False
        # Helper recursive function
        def _delete(node: TrieNode, depth: int) -> bool:
            if depth == len(word):
                # Word not present as end of another word
                if not node.is_end:
                    return False
                node.is_end = False
                # If node has no children, it can be pruned
                return len(node.children) == 0
            char = word[depth]
            child = node.children.get(char)
            if child is None:
                return False
            should_prune_child = _delete(child, depth + 1)
            if should_prune_child:
                del node.children[char]
                # Return True if current node is not end of another word and has no other children
                return not node.is_end and len(node.children) == 0
            return False
        return _delete(self.root, 0)

    def _find_node(self, prefix: str) -> TrieNode | None:
        """Return the node representing the end of the given prefix, or None if not found."""
        node = self.root
        for char in prefix:
            node = node.children.get(char)
            if node is None:
                return None
        return node

    # Optional: convenience methods for debugging / representation
    def __repr__(self) -> str:
        return f"Trie(root={self.root})"
