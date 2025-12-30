"""
Trie (Prefix Tree) Implementation

A Trie is a tree-like data structure that stores a dynamic set of strings,
where the keys are usually strings. It is used for efficient retrieval of
keys with a common prefix.
"""

class Trie:
    """
    A Trie (Prefix Tree) implementation using dictionary for child nodes.
    
    Each node has:
    - children: a dictionary mapping characters to child Trie nodes.
    - is_end_of_word: a boolean indicating if this node corresponds to the end
      of a word that has been inserted.
    
    Complexity Analysis:
    - Insert: O(L) time, where L is the length of the word.
               O(L) extra space in the worst case (if none of the prefixes exist).
    - Search: O(L) time.
    - startsWith: O(L) time.
    
    The space complexity of the whole trie is O(N * L) in the worst case,
    where N is the number of words and L is the average length.
    However, due to prefix sharing, it is often much less.
    """
    
    def __init__(self):
        """
        Initialize an empty trie node.
        """
        self.children = {}  # dict mapping char -> Trie node
        self.is_end_of_word = False
    
    def insert(self, word: str) -> None:
        """
        Insert a word into the trie.
        
        Args:
            word (str): The word to insert.
        
        Complexity:
            Time: O(L), where L = len(word)
            Space: O(L) additional nodes in the worst case.
        """
        node = self
        for char in word:
            # If character not present, create a new node
            if char not in node.children:
                node.children[char] = Trie()
            node = node.children[char]
        node.is_end_of_word = True
    
    def search(self, word: str) -> bool:
        """
        Search for a whole word in the trie.
        
        Args:
            word (str): The word to search for.
        
        Returns:
            bool: True if the word exists (has been inserted), False otherwise.
        
        Complexity:
            Time: O(L), where L = len(word)
        """
        node = self
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word
    
    def startsWith(self, prefix: str) -> bool:
        """
        Check if any inserted word has the given prefix.
        
        Args:
            prefix (str): The prefix to check.
        
        Returns:
            bool: True if there is any word that starts with the prefix,
                  False otherwise.
        
        Complexity:
            Time: O(L), where L = len(prefix)
        """
        node = self
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


# Example usage and simple tests (can be removed or kept as documentation)
if __name__ == "__main__":
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") == True
    assert trie.search("app") == False
    assert trie.startsWith("app") == True
    trie.insert("app")
    assert trie.search("app") == True
    print("All tests passed.")