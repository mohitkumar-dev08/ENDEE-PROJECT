from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import from app.agent
try:
    from app.agent.orchestrator import AIAgent
    print("✅ AIAgent imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    # Fallback for import
    try:
        from agent.orchestrator import AIAgent
        print("✅ AIAgent imported via fallback")
    except ImportError as e2:
        print(f"❌ Fallback also failed: {e2}")
        AIAgent = None

app = FastAPI(title="Endee AI Agent API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agent with error handling
if AIAgent:
    try:
        agent = AIAgent()
        print("✅ AI Agent initialized")
    except Exception as e:
        print(f"❌ Agent initialization error: {e}")
        agent = None
else:
    agent = None
    print("❌ AIAgent class not available")

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str
    memories_used: int

@app.get("/")
async def root():
    return {
        "message": "Endee AI Agent API", 
        "status": "running",
        "agent_available": agent is not None
    }

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if agent is None:
        return ChatResponse(
            reply="AI Agent is not available. Please check backend setup.",
            memories_used=0
        )
    
    try:
        response = agent.process_query(request.message)
        return ChatResponse(reply=response, memories_used=1)
    except Exception as e:
        print(f"Error processing query: {e}")
        return ChatResponse(
            reply=f"Error processing your request: {str(e)}",
            memories_used=0
        )

@app.get("/api/memory/search")
async def search_memory(q: str = Query("", description="Search query")):
    if not q:
        return {"memories": []}
    
    if agent is None:
        return {"memories": [], "error": "Agent not available"}
    
    try:
        memories = agent.memory.search_memories(q, limit=10)
        return {"memories": memories}
    except Exception as e:
        print(f"Error searching memory: {e}")
        return {"memories": [], "error": str(e)}

@app.get("/api/health")
async def health():
    endee_status = False
    if agent and hasattr(agent, 'memory') and hasattr(agent.memory, 'endee_available'):
        endee_status = agent.memory.endee_available
    
    return {
        "status": "healthy",
        "endee": endee_status,
        "agent_available": agent is not None
    }

@app.get("/api/memory/list")
async def list_memories(limit: int = 50):
    if agent is None:
        return {"memories": [], "error": "Agent not available"}
    
    try:
        memories = agent.memory.get_all_memories(limit)
        return {"memories": memories}
    except Exception as e:
        return {"memories": [], "error": str(e)}

# ========== NEW: Clear Memories Endpoint ==========
@app.post("/api/memory/clear")
async def clear_memories():
    """Clear all memories from the system"""
    if agent is None:
        return {"status": "error", "message": "Agent not available"}
    
    try:
        count = agent.memory.clear_memories()
        return {
            "status": "success", 
            "cleared": count, 
            "message": f"Successfully cleared {count} memories"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

# ========== NEW: Get Memory Stats ==========
@app.get("/api/memory/stats")
async def memory_stats():
    """Get memory statistics"""
    if agent is None:
        return {"status": "error", "message": "Agent not available"}
    
    try:
        stats = agent.memory.get_stats()
        return {"status": "success", "stats": stats}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)