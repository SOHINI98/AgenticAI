import langchain
#from research_agent_part_2.mcp_server.src import tools
print(langchain.__version__)
from langchain_core.tools import Tool
from langchain.agents import create_agent
#from langchain_community.chat_models import ChatOpenAI
#from langchain_community.chat_models import ChatOllama
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()
#Initialize LLM
#llm = ChatOpenAI(temperature=0,model="gpt-4o-mini") #agent brain

llm = ChatOllama(model="qwen2.5")

def get_tools(engine): #Create Tools - giving the agent abilities User asks question
# LLM decides: which tool to call, in what order, how to answer

    return [

        Tool(
            name="high_value_transactions",
            func=lambda _: engine.high_value().head(20).to_string(),
            description="Find transactions above 20000"
        ),

        Tool(
            name="Balance_Risk",
            func=lambda _: engine.balance_risk().head(20).to_string(),
            description="Find transactions close to account balance"
        ),

        Tool(
            name="Odd_Hour_Transactions",
            func=lambda _: engine.odd_hours().head(20).to_string(),
            description="Find night transactions"
        ),

        Tool(
            name="ML_Anomalies",
            func=lambda _: engine.ml_anomalies().head(20).to_string(),
            description="Detect anomalies using machine learning"
        ),

        Tool(
            name="Insights",
            func=lambda _: str(engine.insights()),
            description="Generate audit summary"
        )
    ]
    


def build_agent(engine):

    tools = get_tools(engine)

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="You are a helpful assistant."
    )

    return agent