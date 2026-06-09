class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n1 = len(word1)
        n2 = len(word2)
        i = 0
        s = []

        while i < n1 and i < n2:
            s.append(word1[i])
            s.append(word2[i])
            i += 1
        if i < n1:
            s.append(word1[i:])
        if i < n2:
            s.append(word2[i:])
        
        
        return "".join(s)