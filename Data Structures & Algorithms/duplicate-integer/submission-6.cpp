class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        std::set<int> seen;

        for (int i: nums) {
            if (!seen.contains(i)) {
                seen.insert(i);
            } else {
                return true;
            }
        } 

        return false;

    }
};