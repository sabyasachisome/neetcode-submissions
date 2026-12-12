class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # seen_set= set()
        # l=0
        # max_len= 0
        # for r in range(len(s)):
        #     while s[r] in seen_set:
        #         seen_set.remove(s[l])
        #         l+=1
        #     seen_set.add(s[r])
        #     max_len= max(max_len, r-l+1)
        # return max_len
        if len(s)==0:
            return 0
        left=0
        max_len= float("-inf")
        char_map={}
        for right in range(len(s)):
            if s[right] in char_map and char_map[s[right]]>=left:
                left=char_map[s[right]]+1
            char_map[s[right]]= right
            max_len= max(max_len, right-left+1)
        return max_len




