class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<int> solution;
        vector<pair<int,int>> arr;
        for(int i=0; i<nums.size(); i++){
            arr.push_back({nums[i],i});
        }
        sort(arr.begin(),arr.end());
        int start = 0;
        int end = arr.size() - 1;
        while (start < end) {
            int result = arr[start].first + arr[end].first;
            if (result == target) {
                solution.push_back(arr[start].second);
                solution.push_back(arr[end].second);
                break;
            } else if (result > target) {
                end--;
            } else if(result < target){
                start++;
            }
        }
        return solution;
    }
};
