class StringProcessorTool:
    name = 'string_processor'
    description = 'Performs String Transformations'

    def run(self, command: str):

        if command.startswith('uppercase:'):
            text = command.split(':')[1]
            return text.upper
        
        elif command.startswith('reverse:'):
            text = command.split(':')[1]
            return text[::-1]
        
        return "Unsupported string operation"

