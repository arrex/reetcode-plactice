class Solution1:
    """
    Intuition:
        We can use 2 pointers to traverse each substring. However, we need to
        take into account odd and even palindromes. Thus, at each index, we
        need to check both cases.

    Runtime:
        O(n^2) as a palindromic substring expansion takes at most O(n) steps
        and we have O(n) iterations.

    Memory:
        O(1) since we're only manipulating pointers.
    """

    def longestPalindrome(self, s: str) -> str:
        res = ""

        for i in range(len(s)):
            # odd palindrome
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > len(res):
                    res = s[l : r + 1]

                l -= 1
                r += 1

            # even palindrome
            if i + 1 < len(s):
                l, r = i, i + 1
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    if r - l + 1 > len(res):
                        res = s[l : r + 1]

                    l -= 1
                    r += 1

        return res


class Solution2:
    """
    Intuition:
        We can use a look-up matrix to track if a substring starting
        at i and ending at j is palindromic.

        We start by initializing our base cases or palindromic "cores"
        which include all single character substrings and repeating char
        substrings.

    Runtime:
        O(n^2) to init dp cache.

        O(n) to init dp cache base cases.

        O(n^2) to populate cache from base cases.

        Overall, O(n^2) runtime.

    Memory:
        O(n^2) for the dp cache.
    """

    def longestPalindrome(self, s: str) -> str:
        N = len(s)
        # dp[i][j] = true if the substring s[i..j] (inclusive) is a palindrome
        #          = false otherwise
        dp = [[False] * N for _ in range(N)]
        res = ""

        # init base cases
        for i in range(N):
            # odd palindromes
            dp[i][i] = True

            if not res:
                res = s[i]

            # even palindromes
            if i < N - 1:
                is_palindrome = s[i] == s[i + 1]

                if is_palindrome:
                    dp[i][i + 1] = True
                    if len(res) < 2:
                        res = s[i : i + 2]

        for length in range(2, N + 1):
            for ix in range(N - length + 1):
                jx = ix + length - 1
                # need matching chars AND rest of inner substring is palindromic
                is_palindrome = (s[ix] == s[jx]) and dp[ix + 1][jx - 1]

                if is_palindrome:
                    dp[ix][jx] = True
                    if jx - ix + 1 > len(res):
                        res = s[ix : jx + 1]

        return res


class Solution3:
    """
    Intuition:
        Same as Solution1, but instead of repeatedly slicing the input
        string (requires extra memory allocation), we simply keep track
        of the start index of our result and the length of our result.
        This way, we can slice only once at the end.

    Runtime:
        We try each index of the input string which takes O(n) iterations.

        At each index, we expand for both odd and even palindromes which
        can take up to O(n) steps.

        Thus, the worst case runtime is O(n^2).

    Memory:
        O(1) auxiliary space.
    """

    def longestPalindrome(self, s: str) -> str:
        N = len(s)

        startIx, bestLen = 0, 0
        for i in range(N):
            l, r = i, i
            while l >= 0 and r < N and s[l] == s[r]:
                l -= 1
                r += 1

            if r - l - 1 > bestLen:
                startIx, bestLen = l + 1, r - l - 1

            l, r = i, i + 1
            while l >= 0 and r < N and s[l] == s[r]:
                l -= 1
                r += 1

            if r - l - 1 > bestLen:
                startIx, bestLen = l + 1, r - l - 1

        return s[startIx : startIx + bestLen]
