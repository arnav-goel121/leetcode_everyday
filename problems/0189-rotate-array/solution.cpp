class Solution {
public:
    
    void rotate(vector<int>& nums, int k) {
        int end = nums.size()-1;
        int start = 0;
        while(start <= end){
            swap(nums[start],nums[end]);
            start++;
            end--;
        }
        start = 0;
        end = nums.size()-1;
        int target = k%nums.size();
        while(start <= target-1){
            swap(nums[start], nums[target-1]);
            start++;
            target--;
        }
        target = k%nums.size();
        while(target <= end){
            swap(nums[target], nums[end]);
            target++;
            end--;
        }
        return;
    }
};
