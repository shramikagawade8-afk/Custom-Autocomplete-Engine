
from trie import Trie
from max_heap import MaxHeap
from user_history import UserHistory


class AutocompleteEngine:

    def __init__(self):
        self.trie = Trie()
        self.user_history = UserHistory()

    def add_word(self, word, frequency=1):
        self.trie.insert(word, frequency)

    def get_suggestions(self, prefix, user_id=None, limit=5):

        if not prefix:
            return []

        # Find all matching words using Trie
        matching_words = self.trie.search_prefix(prefix)

        # Rank suggestions using Max Heap
        heap = MaxHeap()

        for word, frequency in matching_words:
            heap.insert((frequency, word))

        suggestions = heap.get_top_k(limit)

        # Save search in user history
        if user_id:
            self.user_history.add_search(user_id, prefix)

        return [
            {"word": word, "frequency": frequency}
            for frequency, word in suggestions
        ]

    def get_user_history(self, user_id):
        return self.user_history.get_history(user_id)
