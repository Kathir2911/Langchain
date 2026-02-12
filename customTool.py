from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import tool
from langchain.agents import create_agent

load_dotenv()
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
search_wrapper = DuckDuckGoSearchAPIWrapper()
wiki_wrapper = WikipediaAPIWrapper()


@tool
def search_tool(query: str) -> str:
    """this is a tool to search the news"""
    return search_wrapper.run(query)


@tool
def wikipedia_tool(query: str) -> str:
    """this is a tool to query Wikipedia"""
    return wiki_wrapper.run(query)


@tool
def enterprise_tool(query: str) -> str:
    """this is a tool to send emails to employees"""
    return "Email send"


Toolkit = [search_tool, wikipedia_tool, enterprise_tool]

model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.1,
    max_tokens=1000,
    timeout=30
)


agent = create_agent(model, tools=Toolkit)

# Response : Langgraph.graph.state.compiledStategraph
"""
graph = agent.get_graph()
graph.print_ascii()
"""
question = "What is the latest news in america?"

for step in agent.stream(
    {"messages": [{"role": "user", "content": question}]}, stream_mode="values"
):
    step["messages"][-1].pretty_print()

# Without binding
response = llm.invoke(question)
print(response.content)
