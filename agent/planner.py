import re

class planner:

    def plan(self, query):

        steps = []

        if "add" in query:
            numbers = re.findall(r'\d+\.?\d*', query)
            if len(numbers)>=2:
                steps.append(("calculator",f"{numbers[0]} + {numbers[1]}"))

        if "multiply" in query:
            number = re.findall(r'\d+\.?\d*', query)[-1]
            steps.append(("calculator",f"result * {number}"))

        if "substract" in query:
            number = re.findall(r'\d+\.?\d*', query)[-1]
            steps.append(("calculator", f"result - {number}"))
        
        
        return steps