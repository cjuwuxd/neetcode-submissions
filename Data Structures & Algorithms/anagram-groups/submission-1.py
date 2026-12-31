class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_indices = {}
        output_list = []

        for s in strs:
            sorted_anagram = "".join(sorted(s))
            if sorted_anagram not in anagram_indices:
                anagram_indices[sorted_anagram] = len(output_list)
                output_list.append([])
            output_list[anagram_indices[sorted_anagram]].append(s)

        return output_list