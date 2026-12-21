class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = len(s)
        if len(t) != n:
            return False
        hash_s = defaultdict(int)
        hash_t = defaultdict(int)
        for i in range(n):
            hash_s[s[i]] += 1
            hash_t[t[i]] += 1
        for h in hash_s:
            if hash_s[h] != hash_t[h]:
                return False
        return True