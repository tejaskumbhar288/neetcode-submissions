class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        # result = set()  #here i calcuted unique palindromic substrings just for learning purpose only

        def expand(left, right):
            nonlocal count
            # nonlocal result

            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1
                # result.add(s[left:right+1])

                left -= 1
                right += 1


        for i in range(len(s)):
            #for odd length
            expand(i, i)

            #for even length
            expand(i, i+1)

        # print("Unique palindromic substrings : ", result)
        # print("Count of Unique palindromic substrings : ", len(result))
        return count


