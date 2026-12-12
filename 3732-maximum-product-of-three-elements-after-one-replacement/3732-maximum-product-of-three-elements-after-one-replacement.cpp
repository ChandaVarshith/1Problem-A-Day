class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        int n = nums.size();
        for(int &x:nums){
            x = abs(x);
        }
        sort(nums.begin(),nums.end());

        return 100000LL*nums[n-1]*nums[n-2];        
    }
};