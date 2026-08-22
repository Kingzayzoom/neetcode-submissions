class Solution {
    public boolean hasDuplicate(int[] nums) {
        HashSet<Integer> zay = new HashSet();
        for (int i = 0; i < nums.length; i++)
        {
            if (!zay.add(nums[i]))
            {
                return true;
            }
        }   return false;
        
    }
}