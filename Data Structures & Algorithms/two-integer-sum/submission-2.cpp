class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> hash;

        for (int i = 0; i < nums.size(); i++) {
            hash[nums[i]] = i;
        }

        for (int i = 0; i < nums.size(); i++) {
            int otherNum = target - nums[i];

            for (int k = 0; k < hash.size(); k++) {
                if (hash.contains(otherNum) and hash[otherNum] != i) {
                    return {i, hash[otherNum]};
                }
            }
        }

        return {};

    }
};
