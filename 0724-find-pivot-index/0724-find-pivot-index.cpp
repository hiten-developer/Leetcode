class Solution {
public:
    int pivotIndex(vector<int>& nums) {
        int total = 0;
        for (int x : nums) {
            total += x;
        }
        int lSum = 0;
        int rSum = 0;
        for(int i=0;i<nums.size();i++){
            rSum = total - lSum - nums[i];
            if(lSum == rSum){
                return i;
            }
            lSum = lSum + nums[i];

        }
        return -1;

    }
};