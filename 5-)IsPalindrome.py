def isPalindrome(self, s):
        Left=0
        Right=len(s)-1
        while Left<Right:
            while Left<Right and not self.alphanumericalChecker(s[Left]):
                Left+=1
            while Right>Left and not self.alphanumericalChecker(s[Right]):
                Right-=1
            if s[Left].lower() != s[Right].lower():
                return False
            Left=Left+1
            Right=Right-1
        return True   
'''
Parameters: s is a string 
Type of problem: Two Pointer

1-we Assing the pointers  
    Left: 0(Start of the String)
    Right: Len(s)-1(End of the String)

2-while left < right(to avoid overlapping):
    -While left < right and the character at Left pointer is not alphanumerical, we increase the Left pointer by 1
    -While Right > Left and the character at Right pointer is not alphanumerical, we decrease the Right pointer by 1
        ----> This so non-alphanumerical or blanck spaces can be ignored if exist
    
    -After ignoring Non-alphanumerical characters, we compare the characters at Left and Right pointers in a case-insensitive manner
       -----> if same, continue, else, return False

    return True 

    
    
Overall Runtime: O(N)
'''