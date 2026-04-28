import os
from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_google_genai import ChatGoogleGenerativeAI
import time
import networkx as nx
from langchain_community.chains.graph_qa.base import GraphQAChain
from langchain_community.graphs.networkx_graph import NetworkxEntityGraph

from dotenv import load_dotenv
load_dotenv()


# internal imports
from src.config import MODEL, DATA_FOLDER
from src.data.load_data import load_documents
from src.llm import create_llm 

llm = create_llm(MODEL)


documents = load_documents(DATA_FOLDER)
if not documents:
    raise ValueError("No documents loaded. Check your DATA_FOLDER")
print(f"Loaded {len(documents)} documents")

from src.config import MODEL, GRAPH_CONFIG

llm_transformer = LLMGraphTransformer(
    llm=llm,
    allowed_nodes=GRAPH_CONFIG.get("allowed_nodes"),
    allowed_relationships=GRAPH_CONFIG.get("allowed_relationships"),
    strict_mode=GRAPH_CONFIG.get("strict_mode", True),
    node_properties=GRAPH_CONFIG.get("node_properties", False),
    relationship_properties=GRAPH_CONFIG.get("relationship_properties", False),
    ignore_tool_usage=GRAPH_CONFIG.get("ignore_tool_usage", False),
    additional_instructions=GRAPH_CONFIG.get("additional_instructions", "")
)
graph_documents = llm_transformer.convert_to_graph_documents(documents)
print(graph_documents)

graph = NetworkxEntityGraph()

for doc in graph_documents:
    graph.add_graph_document(doc)
print(graph)
qa_chain = GraphQAChain.from_llm(llm=llm, graph=graph)

# Example query
response = qa_chain.run("Recommend laptops under 70000 with 16GB RAM")
print("\nAnswer:")
print(response)