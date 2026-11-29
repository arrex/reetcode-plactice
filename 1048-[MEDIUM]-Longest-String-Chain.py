class Solution:
    """
    Intuition:
        Instead of trying to build the chain from shortest to longest, we
        build it backwards from longest to shortest. The reasonning behind
        this is that deleting a char from a word is a lot easier than
        generating all potential successors by inserting a char at all
        possible positions.

        We can use the longest increasing subsequence (LIS) DP pattern here.
        In LIS problems, dp[i] denotes the longest subsequence terminating
        at index `i`. In our problem, we model dp[word] to store the longest
        chain ending at word `word`.

        Note that we sort words by length to ensure that all predecessors
        are processed first.

    Runtime:
        Sorting takes O(n log n) time.

        The core loop to populate the dp cache takes O(n * 16) ~ O(n) time.
        The factor of 16 comes from the constraint that the longest word can
        be 16 chars.

        Finding the maximum value takes O(n) time.

        Overall, O(n log n) runtime.

    Memory:
        O(n) for the dp cache.
    """

    def longestStrChain(self, words: list[str]) -> int:
        # sort by len
        words.sort(key=len)

        # dp[word] stores longest chain ending at "word"
        dp = {}
        # since we sorted by len, we ensure that all predecessors
        # of given word have been processed previously (bc they are
        # shorter by def)
        for w in words:
            # base case: every word is chain of len 1
            best = 1

            for i in range(len(w)):
                # omit char to find potential predecessor
                prev = w[:i] + w[i + 1 :]

                if prev in dp and dp[prev] + 1 > best:
                    best = dp[prev] + 1

            dp[w] = best

        return max(dp.values())
