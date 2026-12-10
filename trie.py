
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.frequency = 0


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, frequency=1):
        node = self.root
        word = word.lower()

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end_of_word = True
        node.frequency += frequency

    def search_prefix(self, prefix):
        node = self.root
        prefix = prefix.lower()

        for char in prefix:
            if char not in node.children:
                return []

            node = node.children[char]

        results = []

        def collect_words(current_node, current_word):
            if current_node.is_end_of_word:
                results.append(
                    (current_word, current_node.frequency)
                )

            for char, child_node in current_node.children.items():
                collect_words(child_node, current_word + char)

        collect_words(node, prefix)
        return results
