Appointment Booking Agent API

An AI-powered appointment booking assistant built using FastAPI, LangGraph, Groq LLM, and Qdrant for semantic search.
This system supports intelligent slot management, natural conversation handling, and contextual responses through an LLM.

Features

AI-driven conversation flow using LangGraph

Appointment slot lookup and booking with patient details

Context-aware responses using Qdrant vector search

Integrated with Groq LLM for fast and natural replies

Modular architecture for scalability

REST API powered by FastAPI

Project Structure
backend/
│
├── main.py                       # FastAPI entry point
│
├── api/                          # API endpoints
│   ├── chat.py                   # Chat route for conversation handling
│   ├── reset.py                  # Session reset route
│   └── health.py                 # Health check routes
│
├── agent/                        # LangGraph agent logic
│   ├── appointment_agent.py      # Core agent logic
│   ├── graph.py                  # StateGraph setup
│   └── conditions.py             # Conditional graph flow logic
│
├── tools/                        # LangGraph tools
│   ├── get_free_slots.py         # Get available appointment slots
│   ├── book_slot.py              # Book a specific slot
│   └── casual_response.py        # Handles general or small-talk responses
│
├── services/                     # Integrations and helper services
│   ├── qdrant_service.py         # Qdrant semantic search setup
│   ├── groq_service.py           # Groq LLM integration
│   └── session_manager.py        # Manages sessions and slot storage
│
├── models/                       # Data models
│   ├── schemas.py                # Pydantic schemas for API requests/responses
│   └── state.py                  # AgentState definition for LangGraph
│
└── __init__.py

Setup Instructions
Step 1: Clone the repository

Clone the project repository from your version control system.

Step 2: Create a virtual environment
docker run -p 6333:6333 qdrant/qdrant    # Run Qdrant locally
python -m venv venv
source venv/bin/activate                 # On macOS/Linux
venv\Scripts\activate                    # On Windows

Step 3: Install dependencies
pip install -r requirements.txt


Then, place the PDF file you want to process inside the rag folder and rename it to clinic_information.pdf.

cd backend

Environment Variables

Create a .env file inside the backend/ directory with the following variables:

GROQ_API_KEY=your_groq_api_key_here
QDRANT_URL=http://localhost:6333
COLLECTION_NAME=appointment_tool


Ensure that Qdrant is running locally or remotely before starting the application.

Running the FastAPI Server

First, generate vector embeddings from the PDF:

cd rag
python ingest_data.py
cd ..


Then start the server:

uvicorn main:app --reload


The API will be available at:

http://127.0.0.1:8000

API Endpoints
Method	Endpoint	Description
POST	/chat	Sends a user message and receives the assistant’s reply
POST	/reset	Resets the session by session ID

Example Chat Flow
POST /chat

Request:

{
  "message": "What slots are available tomorrow?",
  "session_id": "user-123"
}


Response:

{
  "ai_message": "Available consultation slots on 08-11-2025: 09:00–09:30, 09:30–10:00, 10:00–10:30",
  "session_id": "user-123",
  "finished": false
}

Technologies Used

FastAPI – backend framework

LangGraph – stateful conversational graph

LangChain Groq – LLM integration

Qdrant – vector similarity search

Sentence Transformers – embeddings for semantic search

Pydantic – data validation

Uvicorn – ASGI server

Testing

You can test the endpoints using cURL, Postman, or the VS Code REST Client.

Example using cURL:

curl -X POST http://127.0.0.1:8000/chat \
-H "Content-Type: application/json" \
-d '{"message": "Book appointment for 10th Nov at 10 AM", "session_id": "test-session"}'

Appointment Booking Agent - Code Flow Documentation

This document provides a detailed yet simple overview of the Appointment Booking Agent API, implemented using FastAPI, LangChain, LangGraph, Groq LLM, and Qdrant.
The system handles natural language appointment booking, slot availability queries, and general conversations.

1. High-Level Overview

The Appointment Booking Agent API:

Uses FastAPI for backend services.

Integrates Groq LLM for natural language understanding and response generation.

Utilizes Qdrant for semantic search and context retrieval.

Manages booking workflows and user sessions dynamically.

2. System Components

FastAPI: Handles API routes and requests.

LangGraph / LangChain: Manages conversational flow and tool execution.

Groq LLM: Processes natural language input and generates intelligent responses.

Qdrant + SentenceTransformer: Handles semantic search for contextual understanding.

In-memory Databases: Stores sessions, appointments, and booking information.

3. Environment Setup

Required environment variables:

GROQ_API_KEY → Groq API key.

QDRANT_URL → Qdrant URL.

COLLECTION_NAME → Name of the vector collection (default: 'appointment_tool').

If GROQ_API_KEY is missing, the program raises an error.

4. Initialization Flow

Load environment variables.

Initialize Groq, Qdrant, and SentenceTransformer clients.

Create FastAPI instance.

Initialize in-memory structures for sessions and bookings.

5. Helper Functions

semantic_search(query, top_k): Retrieves semantically similar text chunks from Qdrant.

ask_groq(prompt): Sends a prompt to the Groq API for response generation.

initialize_slots(date): Initializes default time slots for appointments.

6. LangGraph Tools

get_free_slots(date, appointment_type): Returns readable available slots for the given date.

book_slot(...): Books a selected slot and returns confirmation details.

casual_response(message): Handles casual conversation using Qdrant + Groq LLM.

7. Appointment Agent Logic

The appointment agent decides which tool to execute based on the user’s message.
It ensures valid date formats, collects all required patient details before booking, and maintains a natural conversational tone.

8. Conditional Flow

should_continue(state): Checks if the conversation should continue or end.

extract_messages(): Extracts AI and tool responses from the session state.

9. Graph Structure

Nodes

agent: Processes user input and reasoning.

tools: Executes the selected tool.

Edges

agent → tools: Tool execution.

tools → agent: Conversation continuation.

END: Marks conversation completion.

10. API Endpoints

POST /chat – Handles chat messages, manages sessions, invokes tools, and returns AI responses. Supports multiple users simultaneously.

POST /reset – Resets a given session.

11. Overall Execution Flow
User Message 
    ↓
/chat 
    ↓
Retrieve Session 
    ↓
appointment_agent 
    ↓
Decide Tool 
    ↓
Execute Tool 
    ↓
Return Response

12. Example Conversation Flow

User: “I want to book an appointment tomorrow.”
→ Agent: Calls get_free_slots() and returns available slots.

User: “Book 09:00 slot for John, email john@example.com
.”
→ Agent: Calls book_slot() after validation and returns confirmation.