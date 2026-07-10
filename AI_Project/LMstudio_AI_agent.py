from smolagents import OpenAIServerModel, ToolCallingAgent
#New Agent code

#Model config
Model =OpenAIServerModel(
    model_id="Local-model",
    api_base="http://localhost:1234/v1",
    api_key="Blank",
)

#Create Agent
Agent =ToolCallingAgent(
    name="Clippy",
    model = Model,
    tools =[],
)

UserInput=str(input("Enter your question"))
response = Agent.run(UserInput)
print(f"Agent response:{response}")
