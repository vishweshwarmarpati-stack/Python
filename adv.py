def two_sum(nums, target):
            seen = {}    #stores number:index and checks if any pair exists?
            for i, num in enumerate(nums):      #loop through each number,i=index and num=value
                diff = target - num             #finds needed number.If 2 searches 9-2=7
                if diff in seen:                #checks if needed number exists
                    return [seen[diff], i]
                seen[num] = i                   #if not found,store the number
               
            return []     #not needed because problem guarantees a solution,if no solution helps for safe fallback

nums = list(map(int,input("Enter numbers seperated by spaces:").split()))
target = int(input("Enter target value:"))
print("Output :", two_sum(nums, target))