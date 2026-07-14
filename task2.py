class TrieNode:
    __slots__ = ("children", "value")

    def __init__(self):
        self.children = {}
        self.value = None


class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key: str, value=None) -> None:
        if not isinstance(key, str) or not key:
            raise TypeError(
                f"Illegal argument for put: key = {key} must be a non-empty string"
            )

        current = self.root
        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]

        if current.value is None:
            self.size += 1
        current.value = value


class Homework(Trie):
    def count_words_with_suffix(self, pattern: str) -> int:
        if not isinstance(pattern, str):
            raise TypeError("pattern must be a string")

        if not pattern:
            return self.size

        count = 0
        path = []
        pattern_len = len(pattern)

        def is_suffix_match() -> bool:
            if len(path) < pattern_len:
                return False
            for i in range(1, pattern_len + 1):
                if path[-i] != pattern[-i]:
                    return False
            return True

        def dfs(node: TrieNode) -> None:
            nonlocal count

            if node.value is not None and is_suffix_match():
                count += 1

            for ch, child in node.children.items():
                path.append(ch)
                dfs(child)
                path.pop()

        dfs(self.root)
        return count

    def has_prefix(self, prefix: str) -> bool:
        if not isinstance(prefix, str):
            raise TypeError("prefix must be a string")

        if not prefix:
            return self.size > 0

        node = self.root

        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]

        return True
