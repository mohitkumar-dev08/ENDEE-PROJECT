import React, { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { Search, X, Clock, Hash } from 'lucide-react'
import { searchMemory, getMemories } from '../services/api'
import '../styles/components/MemoryPanel.css'

const MemoryPanel = ({ onClose }) => {
  const [searchQuery, setSearchQuery] = useState('')
  const [memories, setMemories] = useState([])
  const [loading, setLoading] = useState(false)

  const fetchMemories = async () => {
    setLoading(true)
    try {
      // If search query, search; else get all
      let results
      if (searchQuery.trim()) {
        results = await searchMemory(searchQuery)
        setMemories(results.memories || [])
      } else {
        // Get all memories
        const response = await fetch('http://localhost:8000/api/memory/list')
        const data = await response.json()
        setMemories(data.memories || [])
      }
    } catch (error) {
      console.error('Error fetching memories:', error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchMemories()
  }, [])

  const handleSearch = async () => {
    fetchMemories()
  }

  return (
    <div className="memory-panel">
      <div className="panel-header">
        <h2>
          <Clock size={18} />
          Memory Vault
        </h2>
        <button onClick={onClose} className="panel-close">
          <X size={18} />
        </button>
      </div>

      <div className="search-area">
        <div className="search-wrapper">
          <div className="search-input-wrapper">
            <Search className="search-icon" size={16} />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
              placeholder="Search memories..."
              className="search-input"
            />
          </div>
          <button
            onClick={handleSearch}
            disabled={loading}
            className="search-button"
          >
            {loading ? '...' : 'Search'}
          </button>
        </div>
      </div>

      <div className="memories-list">
        {memories.length === 0 ? (
          <div className="empty-memories">
            <Hash size={32} />
            <p>No memories found</p>
            <p>Start a conversation to create memories</p>
          </div>
        ) : (
          memories.map((memory, idx) => (
            <motion.div
              key={idx}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: idx * 0.05 }}
              className="memory-card"
            >
              <p className="memory-text">{memory.text}</p>
              <div className="memory-meta">
                <Clock size={10} />
                <span>{new Date(memory.timestamp * 1000).toLocaleString()}</span>
              </div>
            </motion.div>
          ))
        )}
      </div>
    </div>
  )
}

export default MemoryPanel