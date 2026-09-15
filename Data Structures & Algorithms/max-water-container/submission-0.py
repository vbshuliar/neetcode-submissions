class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start, end = 0, len(heights) - 1
        max_height = 0
        
        while start < end:
            temp_height = (end - start) * min(heights[start], heights[end])
            if temp_height > max_height:
                max_height = temp_height
            
            if heights[start] < heights[end]:
                start += 1
            else:
                end -= 1
        
        return max_height