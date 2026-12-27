class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        result = []
        k = len(p)

        if k > len(s):
            return result

        freq = {}
        window_freq = {}

        for ch in p:
            freq[ch] = freq.get(ch, 0) + 1

        for i in range(len(s)):
            ch = s[i]
            window_freq[ch] = window_freq.get(ch, 0) + 1

            if i >= k:
                left = s[i - k]
                window_freq[left] -= 1

                if window_freq[left] == 0:
                    del window_freq[left]

            if i >= k - 1:
                if window_freq == freq:
                    result.append(i - k + 1)

        return result