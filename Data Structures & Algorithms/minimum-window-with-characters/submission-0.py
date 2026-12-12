from collections import defaultdict

class Solution(object):
    def minWindow(self, s, t):
        if len(t) > len(s):
            return ""
        
        start_index = 0
        char_count = defaultdict(int)
        min_window = (0, float('inf'))

        for ch in t:
            char_count[ch] += 1
        len_req_chars = len(t)
         
        for end_index, ch in enumerate(s):
            if char_count[ch] > 0:
                len_req_chars -= 1
            char_count[ch] -= 1

            if len_req_chars == 0:
                while True:
                    char_at_start = s[start_index]
                    if char_count[char_at_start] == 0:
                        break
                    char_count[char_at_start] += 1
                    start_index += 1
                
                if end_index - start_index < min_window[1] - min_window[0]:
                    min_window = (start_index, end_index)
                
                char_count[s[start_index]] += 1
                start_index += 1
                len_req_chars += 1
        return "" if min_window[1] > len(s) else s[min_window[0]:min_window[1]+1]