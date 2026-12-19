class Solution:
    """
    Intuition:
        Process the words list elmt-wise and try to match with the
        input string. Terminate when string gets fully consumed.

    Runtime:
        O(n) where n is num of chars in input string since each char
        is consumed at most once.

    Memory:
        O(1).
    """

    def isPrefixString(self, s: str, words: list[str]) -> bool:
        for w in words:
            # consumed entire string
            if not s:
                break

            # curr word longer than remaining string
            if len(w) > len(s):
                return False

            # mismatch
            if w != s[: len(w)]:
                return False

            s = s[len(w) :]

        return not s
