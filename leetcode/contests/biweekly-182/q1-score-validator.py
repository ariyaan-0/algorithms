class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        nums_str = "0123456"
        score = 0
        counter = 0

        for event in events:
            if counter==10:
                break
            if event in nums_str:
                score+=int(event)
            if event=="W":
                counter+=1
            if event == "WD" or event == "NB":
                score+=1
        return [score, counter]


sol = Solution()

events = ["W","W","W","W","W","W","W","W","W","W","W"]
result = sol.scoreValidator(events)
print(result)