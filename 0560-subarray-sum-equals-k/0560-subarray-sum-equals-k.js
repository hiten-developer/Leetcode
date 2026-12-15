/**
 * @param {number[]} nums
 * @param {number} k
 * @return {number}
 */
var subarraySum = function(nums, k) {
     const map = new Map();
    map.set(0, 1);                 
    let runningSum = 0;
    let count = 0;

    for (let i = 0; i < nums.length; i++) {
        runningSum += nums[i];

        if (map.has(runningSum - k)) {            
            count += map.get(runningSum - k);     
        }

        map.set(runningSum, (map.get(runningSum) || 0) + 1);   
    }
    return count;
};