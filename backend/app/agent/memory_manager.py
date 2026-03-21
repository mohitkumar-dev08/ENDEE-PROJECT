# backend/app/agent/memory_manager.py
import json
import os
import time
from typing import List, Dict, Optional

class EndeeMemory:
    def __init__(self, endee_url: str = "http://localhost:8080", collection: str = "agent_memory"):
        """Initialize memory manager - stores only facts, no questions"""
        self.endee_url = endee_url
        self.collection = collection
        self.endee_available = False
        
        # Memory file path
        self.memory_file = os.path.join(os.path.dirname(__file__), '..', '..', 'memories.json')
        
        # Store only factual information
        self.facts = []  # List of facts
        self.facts_id = 0
        self._load_facts()
        
        print(f"✅ Memory manager ready | Facts: {len(self.facts)}")
    
    def _load_facts(self):
        """Load only factual information"""
        try:
            if os.path.exists(self.memory_file):
                with open(self.memory_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.facts = data.get('facts', [])
                    self.facts_id = data.get('facts_id', len(self.facts))
                    print(f"📂 Loaded {len(self.facts)} facts")
            else:
                print("📂 Fresh start")
                self.facts = []
                self.facts_id = 0
        except Exception as e:
            print(f"⚠️ Load error: {e}")
            self.facts = []
            self.facts_id = 0
    
    def _save_facts(self):
        """Save only facts"""
        try:
            os.makedirs(os.path.dirname(self.memory_file), exist_ok=True)
            data = {
                'facts': self.facts,
                'facts_id': self.facts_id,
                'last_updated': time.time()
            }
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"⚠️ Save error: {e}")
    
    def add_memory(self, text: str, metadata: Optional[Dict] = None) -> bool:
        """Add a new fact - only store information, not questions"""
        try:
            clean_text = text.strip()
            if not clean_text:
                return False
            
            # Remove User: prefix if present
            if clean_text.startswith("User:"):
                clean_text = clean_text[5:].strip()
            
            # Don't store AI responses
            if clean_text.startswith("AI:"):
                return False
            
            # Check if it's a question
            question_indicators = [
                '?', 'what', 'where', 'when', 'why', 'how', 'who', 'which',
                'tell me', 'about me', 'my name', 'do i', 'can i', 'am i'
            ]
            
            is_question = False
            text_lower = clean_text.lower()
            
            # If it ends with ?, it's a question
            if clean_text.endswith('?'):
                is_question = True
            
            # If it starts with question words
            question_words = ['what', 'where', 'when', 'why', 'how', 'who', 'which', 'is', 'am', 'are']
            first_word = text_lower.split()[0] if text_lower.split() else ''
            if first_word in question_words:
                is_question = True
            
            # Skip questions
            if is_question:
                print(f"⏭️ Skipping question: {clean_text}")
                return False
            
            # Skip if too short or generic
            if len(clean_text.split()) < 2:
                return False
            
            # Check if fact already exists
            for existing in self.facts:
                if existing['text'].lower() == clean_text.lower():
                    print(f"⏭️ Fact already exists: {clean_text}")
                    return False
            
            # Store fact
            fact_obj = {
                "id": self.facts_id,
                "text": clean_text,
                "metadata": metadata or {},
                "timestamp": time.time()
            }
            
            self.facts.append(fact_obj)
            self.facts_id += 1
            self._save_facts()
            
            print(f"📝 Stored fact: {clean_text}")
            return True
            
        except Exception as e:
            print(f"❌ Error adding fact: {e}")
            return False
    
    def search_memories(self, query: str, limit: int = 5) -> List[Dict]:
        """Search for relevant facts - IMPROVED with singular/plural handling"""
        if not query:
            return []
        
        print(f"🔍 Searching for: '{query}'")
        
        query_lower = query.lower()
        results = []
        
        # ========== IMPROVED: Handle singular/plural variations ==========
        # Create variations of the query
        query_variations = [query_lower]
        
        # Handle common plural/singular patterns
        if query_lower.endswith('s'):
            query_variations.append(query_lower[:-1])  # Remove 's' (hobbies -> hobby)
        elif not query_lower.endswith('s') and len(query_lower) > 3:
            query_variations.append(query_lower + 's')  # Add 's' (hobby -> hobbies)
        
        # Specific word variations
        variations_map = {
            'hobbies': ['hobby', 'hobbies', 'like', 'love', 'play'],
            'hobby': ['hobby', 'hobbies', 'like', 'love', 'play'],
            'name': ['name', 'call', 'called'],
            'live': ['live', 'stay', 'from', 'city'],
            'work': ['work', 'job', 'company', 'do'],
        }
        
        # Add variations based on keywords
        for key, variations in variations_map.items():
            if key in query_lower or query_lower in key:
                query_variations.extend(variations)
        
        # Remove duplicates
        query_variations = list(set(query_variations))
        print(f"   Query variations: {query_variations}")
        
        # ========== IMPROVED: Better category matching ==========
        categories = {
            'name': ['name', 'call', 'called'],
            'location': ['live', 'stay', 'from', 'city', 'pune', 'mumbai', 'delhi', 'bangalore', 'jalandhar'],
            'hobby': ['hobby', 'hobbies', 'like', 'love', 'play', 'cricket', 'football', 'movies', 'music', 'reading', 'guitar', 'games', 'sports'],
            'food': ['food', 'eat', 'pizza', 'burger', 'coffee', 'tea'],
            'work': ['work', 'job', 'company', 'engineer', 'doctor', 'teacher', 'student', 'developer', 'scientist'],
            'pet': ['pet', 'dog', 'cat', 'animal', 'named']
        }
        
        # Determine query category with variations
        query_category = None
        for category, keywords in categories.items():
            if any(kw in query_lower for kw in keywords):
                query_category = category
                break
        
        print(f"   Detected category: {query_category}")
        
        # ========== IMPROVED: Better scoring ==========
        for fact in reversed(self.facts):
            fact_text = fact['text'].lower()
            score = 0
            
            # Check all query variations
            for variation in query_variations:
                if variation in fact_text:
                    score += 0.3
                    # Higher score if it's an exact match
                    if variation == fact_text:
                        score += 0.2
            
            # Category-based matching
            if query_category:
                if any(kw in fact_text for kw in categories[query_category]):
                    score += 0.4
                    
                    # Special handling for hobbies
                    if query_category == 'hobby':
                        if any(word in fact_text for word in ['play', 'cricket', 'football', 'like', 'love']):
                            score += 0.3
            
            # Check for key information
            key_phrases = [
                ('name', 'name', 'call'),
                ('hobby', 'play', 'like', 'love', 'cricket', 'football'),
                ('live', 'live', 'stay', 'from'),
                ('work', 'work', 'job', 'company')
            ]
            
            for category, *keywords in key_phrases:
                if category in query_lower:
                    if any(kw in fact_text for kw in keywords):
                        score += 0.3
            
            # Cap score at 1.0
            score = min(score, 1.0)
            
            if score > 0.3:
                results.append({
                    "text": fact['text'],
                    "score": score,
                    "timestamp": fact['timestamp']
                })
        
        # Sort by score
        results.sort(key=lambda x: x["score"], reverse=True)
        
        # Remove duplicates
        seen = set()
        unique_results = []
        for r in results:
            if r["text"] not in seen:
                seen.add(r["text"])
                unique_results.append(r)
        
        final_results = unique_results[:limit]
        
        print(f"   Found {len(final_results)} relevant facts")
        for res in final_results:
            print(f"   - {res['text'][:50]} (score: {res['score']:.2f})")
        
        return final_results
    
    def get_all_memories(self, limit: int = 50) -> List[Dict]:
        """Get all stored facts"""
        return [{"text": f["text"], "timestamp": f["timestamp"]} for f in reversed(self.facts[-limit:])]
    
    def clear_memories(self) -> int:
        """Clear all facts"""
        count = len(self.facts)
        self.facts = []
        self.facts_id = 0
        
        if os.path.exists(self.memory_file):
            try:
                os.remove(self.memory_file)
                print(f"🗑️ Deleted memory file")
            except Exception as e:
                print(f"⚠️ Could not delete memory file: {e}")
        
        print(f"🗑️ Cleared {count} facts")
        return count
    
    def get_stats(self) -> Dict:
        """Get memory statistics"""
        return {
            "total_facts": len(self.facts),
            "endee_available": self.endee_available,
            "collection": self.collection,
            "memory_file": self.memory_file
        }