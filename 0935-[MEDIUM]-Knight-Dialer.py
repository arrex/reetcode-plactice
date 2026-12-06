class Solution:
    """
    Intuition:
        We can use a bottom up dp approach. Our base case for each
        starting digit is 1 since we don't need to jump to construct
        a number of a single digit.

        Then, from each digit, the number of numbers we can create
        is the number of valid destinations we can jump to. For
        instance, we can jump to 6 or 8 from digit 1, so we can form
        2 numbers if starting at 1.

        Along the way, we can end up at the same number from different
        prefixes, so we track frequency and compute subsequent values
        based on the frequency of the current digit. So if 2 paths lead
        to digit 1, and digit 1 leads to 2 valid cells, then for each
        destination I can construct 2 numbers (i.e. 4 in total given
        we have 2 destinations).

        Let F_l(d) be the num of phone numbers of len `l` ending at
        digit `d`. The recurrence relation becomes:

        F_{l + 1}(d) = sum(F_l(s)) where s and d form a valid src to
        dest jump.

    Runtime:
        O(10) ~ O(1) to init dp base cases.

        O(n * 10) ~ O(n) to iterate through all jumps.

        Overall, O(n) runtime.

    Memory:
        O(10) ~ O(1) for the dp caches.
    """

    def knightDialer(self, n: int) -> int:
        MOD = 10**9 + 7

        # encode valid jumps as exhaustive dict since
        # only 10 cells (small)
        jumps = {
            1: [6, 8],
            2: [7, 9],
            3: [4, 8],
            4: [0, 3, 9],
            5: [],
            6: [0, 1, 7],
            7: [2, 6],
            8: [1, 3],
            9: [2, 4],
            0: [4, 6],
        }

        freq = [1] * 10
        for _ in range(n - 1):
            nextFreq = [0] * 10

            for src, f in enumerate(freq):
                for dest in jumps[src]:
                    nextFreq[dest] = (nextFreq[dest] + f) % MOD

            freq = nextFreq

        return sum(freq) % MOD
