class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars= [(i,j) for i,j in zip(position, speed)]
        # print(cars)
        cars.sort(reverse=True)
        # print(cars)

        stack=[]

        for x,y in cars:
            time=(target-x)/y
            stack.append(time)

            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop() 

        return len(stack)           
                


        