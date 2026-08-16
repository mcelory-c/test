class Solution:
    def stoneGameIX(self, stones: List[int]) -> bool:
        a = 0
        b = len(stones)
        for i in range(b):
            for j in range(len(stones)):
                k = random.randint(0,len(stones)-1)
                c = a
                c += stones[k]
                if c % 3 == 0:
                    continue
                else:
                    break    
            a += stones[k]
            del stones[k]
            if a % 3 ==0 and i % 2 == 0:
                return False
                break
            elif a % 3 == 0 and i % 2 !=0:
                return True
                break
            elif a % 3 != 0 and i == b-1:
                return False
            else:
                continue
