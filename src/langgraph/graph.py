from typing_extensions import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv
from src.llms.gemini_model import get_gemini

load_dotenv()

class State(TypedDict):
    messages: Annotated[list, add_messages]

graph = StateGraph(State)

def node(state: State):
    # Debug prints to help identify the issue
    print(f"get_gemini type: {type(get_gemini)}")
    
    model = get_gemini()
    print(f"model type: {type(model)}")
    print(f"model has invoke: {hasattr(model, 'invoke')}")
    
    response = model.invoke(state["messages"])
    return {"messages": [response]}

graph.add_node("graph_node", node)
graph.add_edge(START, "graph_node")
graph.add_edge("graph_node", END)

compiled = graph.compile()

result = compiled.invoke({"messages": "Hi my name is BOB"})
print("result:", result)
