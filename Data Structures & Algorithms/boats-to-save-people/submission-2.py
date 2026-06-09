class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        count = 0
        l = 0
        r = len(people)-1

        while l <= r:
            s = people[l] + people[r]
            if s > limit:
                count += 1
                print(people[r])
                r -= 1
            else:
                count +=1
                l += 1
                r -= 1
        return count