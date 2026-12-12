from collections import defaultdict, Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict = defaultdict(list)
        for s in strs:
            ele = tuple(sorted(Counter(s).items()))
            anagram_dict[ele].append(s)
        return [list(ele) for ele in anagram_dict.values()]
            
        