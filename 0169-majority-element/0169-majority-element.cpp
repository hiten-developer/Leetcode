class Solution {
public:
    int majorityElement(vector<int>& nums) {
        int ans = 0;
        unordered_map<int , int>mp;
        for(int x : nums){
            mp[x]++;
        }

        for(auto &p : mp){
            if(p.second > (nums.size()/2)){
                ans = p.first;
            }
        }
        return ans;
    }
};