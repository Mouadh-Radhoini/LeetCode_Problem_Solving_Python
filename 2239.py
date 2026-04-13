


nums=[-4,6,9,1,-4,5,-2,-1]


def close_to_zero( nums ) : 

    small=nums[0]

    for i in nums  : 
        if abs (small) > abs (i) : 
            small= i 



    if small <0 and abs (small) in nums  : 
        return abs (small) 
    else : 
        return small 






small=close_to_zero(nums) 
print(small) 



