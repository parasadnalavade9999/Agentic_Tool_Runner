from agent.agent import Agent

def main():

    agent = Agent()

    query = input("Enter your task: ")

    result = agent.run(query)

    print("Final Result:", result)


if __name__ == "__main__":
    main()