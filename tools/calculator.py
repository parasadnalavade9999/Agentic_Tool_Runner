class CalculatorTool:

    name = 'calculator'
    description = 'Performs arithmetic calculations'

    def run(self, expression: str):
        try:
            result = eval(expression)
            return result
        except Exception as e:
            return f"Calculation Error: {str(e)}"
