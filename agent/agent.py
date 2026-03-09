from agent.planner import planner
from agent.executor import AgentExecutor
from tools.calculator import CalculatorTool
from tools.string_tools import StringProcessorTool

class Agent:

    def __init__(self):
        
        tools=[
            CalculatorTool(),
            StringProcessorTool()
        ]

        self.planner = planner()
        self.executor = AgentExecutor()
    
    def run(self, query):
        plan = self.planner.plan(query)

        result = self.executor.run(plan)

        return result