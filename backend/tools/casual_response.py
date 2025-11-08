from langchain_core.tools import tool
from services.qdrant_service import semantic_search
from services.groq_service import ask_groq, llm_for_tools
from langchain_core.messages import SystemMessage, HumanMessage

@tool
def casual_response(message: str) -> str:
    """
    Uses Qdrant + Groq LLM to answer general or context-based questions.
    """
    try:
        top_chunks = semantic_search(message, top_k=2)
        context = "\n\n".join(top_chunks) if top_chunks else "No specific context found."
        prompt = f"""
You are a friendly assistant. Use the provided context to answer naturally.

Context:
{context}

User question: {message}
Answer:
"""
        return ask_groq(prompt).strip()
    except Exception:
        system_prompt = SystemMessage(content="You are a friendly assistant.")
        human_message = HumanMessage(content=message)
        response = llm_for_tools.invoke([system_prompt, human_message])
        return response.content
