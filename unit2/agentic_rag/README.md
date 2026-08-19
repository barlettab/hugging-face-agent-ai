# Agentic RAG with smolagents

A hands-on implementation of Retrieval-Augmented Generation (RAG) and Agentic RAG using smolagents, LangChain, and a custom knowledge base.

This project follows the Agentic RAG section of the Hugging Face Agents Course.

## What is RAG?

Retrieval-Augmented Generation (RAG) combines information retrieval with an LLM.

Instead of relying only on the model's internal knowledge, the system retrieves relevant information from an external knowledge base and uses it as context to generate an answer.

Question → Retriever → Relevant Documents → LLM → Answer

## What is Agentic RAG?

Agentic RAG adds an agent that controls the retrieval process.

Instead of always following the same retrieval pipeline, the agent can decide how to use its available tools to solve a task.

User → Agent → Retrieval Tool → Knowledge Base → Retrieved Information → Agent → Final Answer

## What I Built

This project follows the Custom Knowledge Base Tool demonstration from the Hugging Face Agents Course.

In the course demonstration, a custom knowledge base is created with party-planning information. The documents are processed with RecursiveCharacterTextSplitter, indexed with a BM25Retriever, and exposed to a CodeAgent through a custom smolagents tool.

I reproduced and adapted the Hugging Face Agentic RAG demonstration, implementing the retrieval workflow independently and exploring how the agent interacts with the custom retrieval tool.

The implementation includes:

- A custom knowledge base with superhero-themed party ideas
- Document creation using LangChain Document
- Document chunking with RecursiveCharacterTextSplitter
- BM25 retrieval using BM25Retriever
- A custom PartyPlanningRetrieverTool
- A CodeAgent connected to the retrieval tool
- LLM-generated responses based on retrieved information

During testing, the agent was able to break the original request into multiple retrieval queries:

luxury superhero party entertainment ideas

luxury superhero party catering menu

luxury superhero party decorations

It then retrieved information from the knowledge base and combined the results into a final response.

The main difference is that the course provides the demonstration as part of the learning material, while this project reimplements the example independently, with my own code structure and execution environment, to understand how the components work together.

## Architecture

CodeAgent → Party Planning Tool → BM25 Retriever → Knowledge Base → Retrieved Documents → Agent → Final Response

## RAG vs Agentic RAG

A traditional RAG pipeline generally follows a predefined flow:

Question → Retrieval → Context → LLM → Answer

In this project, the agent controls how retrieval is used:

Question → Agent → Decides what to retrieve → Retrieval Tool → Results → Agent → Answer

This is the main concept explored in this project.

## Tech Stack

* Python
* smolagents
* LangChain
* BM25
* Hugging Face Inference

## Run

Install the dependencies:

pip install smolagents langchain-community langchain-text-splitters rank_bm25

Then run:

python agentic_rag.py

## What I Learned

This project helped me understand the relationship between retrieval, tools, LLMs, and agents.

The main takeaway:

RAG provides the retrieval layer, while Agentic RAG gives the agent control over how retrieval is used to solve a task.

## Reference

Based on the Hugging Face Agents Course — Building Agentic RAG Systems.
