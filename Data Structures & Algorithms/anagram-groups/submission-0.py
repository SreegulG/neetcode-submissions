from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_map = defaultdict(list)
        for word in strs:
            d = {}
            for i in range(ord('a'),ord('z')+1):
                for ch in word:
                    if ch == chr(i):
                        d[ch] = d.get(ch,0) + 1
            w_map = "".join([k+str(v) for k,v in d.items()])
            word_map[w_map].append(word)
        return list(word_map.values())