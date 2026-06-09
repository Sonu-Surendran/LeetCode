    def maxArea(self, height: List[int]) -> int:
        start, end = 0, len(height)-1
        tmp_area = 0
        max_area = 0

        while start<=end:
            left = height[start]
            right = height[end]
            length = end-start

            if left<=right:
                tmp_area = left * length
                start += 1
            else:
                tmp_area = right * length
                end -= 1
            
            if tmp_area>max_area: max_area = tmp_area 
        
        return max_area