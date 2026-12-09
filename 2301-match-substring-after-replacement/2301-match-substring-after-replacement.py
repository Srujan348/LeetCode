from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = defaultdict(set)
        for old, new in mappings:
            mp[old].add(new)

        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                sc, subc = s[i + j], sub[j]
                if sc != subc and sc not in mp[subc]:
                    matched = False
                    break
            if matched:
                return True

        return False
