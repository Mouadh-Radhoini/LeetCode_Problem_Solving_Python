


def merging(word1,word2) :
     ch="" 
     i=0 
     while( i <len(word1) and i <len(word2)): 
         ch= ch+ word1[i] + word2[i]
         i+=1 
     if (i == len(word1)) : 
         ch=ch + word2[i:] 
     else :
         ch=ch + word1[i:]

     return ch



ch=merging("mouadh" , "bata")
print(ch) 


        
