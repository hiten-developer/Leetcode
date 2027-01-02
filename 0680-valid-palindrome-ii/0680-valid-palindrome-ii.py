class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        while(left <= right):
            if(s[left] == s[right]):
                left += 1
                right -= 1
            else:
                left_skp_res = self.isPalindrome(s,left+1,right)
                right_skp_res = self.isPalindrome(s,left,right-1)
                if(left_skp_res == True or right_skp_res == True):
                    return True
                else:
                    return False

        return True

    def isPalindrome(self,s,left,right):
        while(left <= right):
            if(s[left] == s[right]):
                left += 1
                right -= 1
            else:
                return False
        return True

    