from langchain_community.docstore.document import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.retrievers import BM25Retriever

from smolagents import (
    Tool,
    CodeAgent,
    InferenceClientModel,
    DuckDuckGoSearchTool,
)

# 1. Knowledge base
party_ideas = [
    {
        "text": "A superhero-themed masquerade ball with luxury decor, including gold accents and velvet curtains.",
        "source": "Party Ideas 1",
    },
    {
        "text": "Hire a professional DJ who can play themed music for superheroes like Batman and Wonder Woman.",
        "source": "Entertainment Ideas",
    },
    {
        "text": "For catering, serve dishes named after superheroes, like The Hulk's Green Smoothie and Iron Man's Power Steak.",
        "source": "Catering Ideas",
    },
    {
        "text": "Decorate with iconic superhero logos and projections of Gotham and other superhero cities around the venue.",
        "source": "Decoration Ideas",
    },
    {
        "text": "Interactive VR experiences can allow guests to engage in superhero simulations or compete in themed games.",
        "source": "Entertainment Ideas",
    },
]


# 2. Convert the knowledge base into LangChain Documents
source_docs = [
    Document(
        page_content=idea["text"],
        metadata={"source": idea["source"]},
    )
    for idea in party_ideas
]


# 3. Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
)

docs_processed = text_splitter.split_documents(source_docs)


# 4. Create the BM25 retriever
retriever = BM25Retriever.from_documents(
    docs_processed,
    k=3,
)

class PartyPlanningRetrieverTool(Tool):
    name = "party_planning_retriever"

    description = (
        "Searches a knowledge base for relevant ideas about "
        "luxury superhero-themed party planning."
    )

    inputs = {
        "query": {
            "type": "string",
            "description": (
                "A search query related to party planning, "
                "decorations, entertainment, or catering."
            ),
        }
    }

    output_type = "string"

    def __init__(self, retriever, **kwargs):
        super().__init__(**kwargs)
        self.retriever = retriever

    def forward(self, query: str) -> str:
        results = self.retriever.invoke(query)

        return "\n\n".join(
            [
                f"Source: {doc.metadata['source']}\n"
                f"Content: {doc.page_content}"
                for doc in results
            ]
        )


party_planning_retriever = PartyPlanningRetrieverTool(retriever)
search_tool = DuckDuckGoSearchTool()

# 5. Create the agent
agent = CodeAgent(
    tools=[
        party_planning_retriever,
        search_tool,
    ],
    model=InferenceClientModel(
        model_id="Qwen/Qwen3-32B"
    ),
)

# 6. Ask the agent
response = agent.run(
    "Find ideas for a luxury superhero-themed party, "
    "including entertainment, catering, and decoration."
)

print("\nFinal answer:\n")
print(response)
