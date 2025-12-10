class Solution:
    def findMaxAverage(self, nums, k):
        """
        Sliding Window Approach
        - Compute initial window sum for first k elements
        - Slide the window by 1 position at a time
        - Update the sum by removing outgoing element and adding incoming element
        - Track the maximum window sum found
        
        Time Complexity: O(N)
        Space Complexity: O(1)
        """

        # Step 1: sum of first window of size k
        window_sum = sum(nums[:k])
        max_sum = window_sum

        # Step 2: slide the window
        for i in range(k, len(nums)):
            # Remove outgoing element, add incoming element
            window_sum += nums[i] - nums[i - k]

            # Update maximum sum seen so far
            if window_sum > max_sum:
                max_sum = window_sum

        # Return the maximum average
        return max_sum / k
