# backend/app/agent/orchestrator.py
import time
import os
import json
from typing import List, Dict, Optional

# Import memory manager
try:
    from .memory_manager import EndeeMemory
except ImportError:
    try:
        from memory_manager import EndeeMemory
    except ImportError:
        print("❌ Could not import EndeeMemory")
        EndeeMemory = None

# Check for Ollama
try:
    import ollama
    OLLAMA_AVAILABLE = True
except ImportError:
    OLLAMA_AVAILABLE = False
    print("⚠️ Ollama not installed. Run: pip install ollama")

class AIAgent:
    def __init__(self, endee_url: str = "http://localhost:8080"):
        """Initialize the AI Agent with memory and Ollama"""
        self.memory = None
        self.ollama_available = False
        self.endee_url = endee_url
        
        print("🚀 Initializing AI Agent...")
        
        # Initialize memory
        try:
            if EndeeMemory:
                self.memory = EndeeMemory(endee_url=endee_url)
                print("✅ Memory manager initialized")
            else:
                print("⚠️ Memory manager not available")
        except Exception as e:
            print(f"⚠️ Memory manager error: {e}")
            self.memory = None
        
        # Check Ollama
        self.ollama_available = self._check_ollama()
        
        print(f"✅ AI Agent ready | Ollama: {'Available' if self.ollama_available else 'Not available'}")
    
    def _check_ollama(self) -> bool:
        """Check if Ollama is available"""
        if not OLLAMA_AVAILABLE:
            return False
        try:
            response = ollama.list()
            models = response.get('models', [])
            if models:
                print(f"✅ Ollama models: {[m.get('name', '') for m in models]}")
                return True
            else:
                print("⚠️ Run: ollama pull llama2")
                return False
        except Exception as e:
            print(f"⚠️ Ollama not running: {e}")
            return False
    
    def process_query(self, user_query: str) -> str:
        """Process user query with Ollama intelligence"""
        try:
            if not user_query or not user_query.strip():
                return "Please enter a message."
            
            user_query = user_query.strip()
            
            # Handle clear command
            if user_query.lower() in ['clear', 'clear_memories', 'delete memories', '/clear']:
                if self.memory:
                    count = self.memory.clear_memories()
                    return f"✅ Cleared {count} memories."
                else:
                    return "⚠️ Memory system not available."
            
            # Get all relevant memories
            all_facts = []
            if self.memory:
                all_facts = self.memory.get_all_memories(limit=20)
                print(f"📚 Total facts: {len(all_facts)}")
            
            # Use Ollama for intelligent response
            if self.ollama_available:
                return self._ask_ollama_with_memory(user_query, all_facts)
            else:
                return self._simple_response(user_query, all_facts)
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Sorry, I encountered an error: {str(e)}"
    
    def _ask_ollama_with_memory(self, query: str, facts: List[Dict]) -> str:
        """Generate intelligent response using Ollama with all memories"""
        
        # Format memories for context
        if facts:
            memory_text = "\n".join([f"- {fact['text']}" for fact in facts[-10:]])  # Last 10 facts
            context = f"""Here's what I know about the user from our conversation:
{memory_text}

Current question: {query}

Instructions:
1. Answer naturally based on the memories above
2. If the memory contains the answer, use it
3. If not, politely say you don't know and ask
4. Be friendly and conversational
5. Keep response short (1-2 sentences)"""
        else:
            context = f"""The user asks: "{query}"

Instructions:
1. Since you don't have any memory yet, politely say you don't know
2. Ask the user to tell you about it
3. Be friendly and encouraging
4. Keep response short (1-2 sentences)"""
        
        try:
            # Try available models
            response = ollama.chat(
                model='llama2',  # or 'tinyllama', 'mistral'
                messages=[{'role': 'user', 'content': context}],
                options={
                    'temperature': 0.7,
                    'num_predict': 100,
                    'top_p': 0.9
                }
            )
            reply = response['message']['content'].strip()
            print(f"🤖 Ollama response: {reply[:100]}...")
            
            # Store new information (if it's not a question)
            is_question = query.endswith('?') or query.lower().startswith(('what', 'where', 'when', 'why', 'how', 'who'))
            if not is_question and self.memory:
                # Store user's statement as fact
                self.memory.add_memory(query)
            
            return reply
            
        except Exception as e:
            print(f"❌ Ollama error: {e}")
            return self._simple_response(query, facts)
    
    def _simple_response(self, query: str, facts: List[Dict]) -> str:
        """Fallback when Ollama is not available"""
        is_question = query.endswith('?') or query.lower().startswith(('what', 'where', 'when', 'why', 'how', 'who'))
        
        if is_question:
            # Search for relevant facts
            relevant = []
            query_lower = query.lower()
            
            for fact in facts:
                fact_text = fact['text'].lower()
                # Check if fact is relevant to the question
                if 'name' in query_lower and ('name' in fact_text or 'call' in fact_text):
                    relevant.append(fact)
                elif 'hobby' in query_lower and any(word in fact_text for word in ['play', 'cricket', 'football', 'like', 'love']):
                    relevant.append(fact)
                elif 'live' in query_lower and any(word in fact_text for word in ['live', 'stay', 'from']):
                    relevant.append(fact)
                elif query_lower in fact_text:
                    relevant.append(fact)
            
            if relevant:
                if len(relevant) == 1:
                    return relevant[0]['text']
                else:
                    response = "Here's what I know:\n"
                    for i, fact in enumerate(relevant[:3], 1):
                        response += f"{i}. {fact['text']}\n"
                    return response.strip()
            else:
                return "I don't have that information yet. Please tell me! 📝"
        else:
            # Store new information
            if self.memory:
                self.memory.add_memory(query)
                return f"✅ Got it! I'll remember: {query}"
            else:
                return "Memory system not available."
    
    def get_memories(self) -> List[Dict]:
        if self.memory:
            return self.memory.get_all_memories()
        return []
    
    def clear_memories(self) -> int:
        if self.memory:
            return self.memory.clear_memories()
        return 0
    
    def get_stats(self) -> Dict:
        stats = {
            "ollama_available": self.ollama_available,
            "memory_available": self.memory is not None,
            "endee_url": self.endee_url
        }
        if self.memory:
            stats.update(self.memory.get_stats())
        return stats