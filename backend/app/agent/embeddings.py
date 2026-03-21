# backend/app/agent/embeddings.py
import numpy as np
from typing import List, Union
import hashlib

class EmbeddingModel:
    """Simple embedding model for text vectorization"""
    
    def __init__(self, dimension: int = 384):
        self.dimension = dimension
        print(f"✅ Embedding model initialized with dimension {dimension}")
    
    def encode_single(self, text: str) -> np.ndarray:
        """Encode single text to vector"""
        # Create a deterministic embedding based on text content
        vector = np.zeros(self.dimension)
        
        # Use hash of text to generate embeddings
        text_hash = hashlib.md5(text.encode()).hexdigest()
        
        # Simple but effective: use character positions
        for i, char in enumerate(text[:200]):  # Limit length
            # Use character code and position to set vector values
            idx = (i * 31 + ord(char)) % self.dimension
            vector[idx] += ord(char) / 255.0
        
        # Add hash-based influence
        for i in range(min(len(text_hash), 16)):
            idx = i * 24 % self.dimension
            vector[idx] += ord(text_hash[i]) / 255.0
        
        # Normalize
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = vector / norm
        
        return vector
    
    def encode_batch(self, texts: List[str]) -> np.ndarray:
        """Encode multiple texts to vectors"""
        vectors = []
        for text in texts:
            vectors.append(self.encode_single(text))
        return np.array(vectors)