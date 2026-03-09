class AgentExecutor:
    def __init__(self, tools):
        self.tools = {tool.name: tool for tool in tools}
    
    def run(self, plan):
        context = {"result" : None}

        for step in plan:
            tool_name, expression = step
            tools = self.tools.get(tool_name)

            if not tool:
                return "tool not found"
            
            expression = expression.replace("result", str(context["result"]))

            output = tool.run(expression)

            context["result"] = output

        return context["result"]

