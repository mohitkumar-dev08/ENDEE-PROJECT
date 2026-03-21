import React from 'react'
import { motion } from 'framer-motion'
import { 
  Database, Zap, Brain, Cpu, Sparkles, 
  Infinity, ChevronRight, Server, Activity,
  Layers, Clock, Shield
} from 'lucide-react'
import '../styles/components/Sidebar.css'

const Sidebar = ({ onClose }) => {
  const features = [
    { icon: Database, name: 'Endee Vector DB', desc: 'High-performance vector search', color: '#667eea' },
    { icon: Layers, name: 'Persistent Memory', desc: 'Remembers past conversations', color: '#c084fc' },
    { icon: Zap, name: 'Real-time Response', desc: 'Fast semantic search', color: '#f472b6' },
    { icon: Cpu, name: 'Local LLM Support', desc: 'Ollama integration', color: '#a855f7' },
  ]

  const system = [
    { icon: Server, name: 'Vector Storage', desc: '384-dim embeddings' },
    { icon: Activity, name: 'Active Sessions', desc: 'Real-time queries' },
    { icon: Shield, name: 'Data Privacy', desc: 'Local processing' },
  ]

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <div className="sidebar-logo">
          <div className="sidebar-logo-icon">
            <div className="sidebar-logo-icon-glow" />
            <Sparkles />
          </div>
          <div className="sidebar-logo-text">
            <span>Memory Agent</span>
            <small>Powered by Endee</small>
          </div>
        </div>
        <button onClick={onClose} className="sidebar-close">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M18 6L6 18M6 6l12 12" />
          </svg>
        </button>
      </div>

      {/* Memory Stats */}
      <div className="memory-stats-section">
        <div className="section-title">
          <Brain size={14} />
          <span>Memory Vault</span>
        </div>
        <div className="stats-card">
          <div className="stats-value">
            <Infinity size={36} strokeWidth={1.5} />
          </div>
          <div className="stats-label">Vector-based semantic memory</div>
        </div>
      </div>

      {/* Features Section */}
      <div className="features-section">
        <div className="section-title">
          <Zap size={14} />
          <span>Core Features</span>
        </div>
        <div className="features-grid">
          {features.map((feature, idx) => (
            <motion.div
              key={idx}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: idx * 0.1 }}
              className="feature-card"
            >
              <div className="feature-icon-wrapper">
                <feature.icon />
              </div>
              <div className="feature-info">
                <div className="feature-name">{feature.name}</div>
                <div className="feature-desc">{feature.desc}</div>
              </div>
              <ChevronRight size={14} className="feature-arrow" />
            </motion.div>
          ))}
        </div>
      </div>

      {/* System Section */}
      <div className="system-section">
        <div className="section-title">
          <Server size={14} />
          <span>System Status</span>
        </div>
        {system.map((item, idx) => (
          <motion.div
            key={idx}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 + idx * 0.1 }}
            className="system-card"
          >
            <div className="system-card-header">
              <item.icon />
              <h4>{item.name}</h4>
            </div>
            <p>{item.desc}</p>
          </motion.div>
        ))}
      </div>

      {/* Powered By */}
      <div className="powered-section">
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: 0.7 }}
          className="powered-card"
        >
          <p>Powered by</p>
          <p>Endee Vector Database</p>
        </motion.div>
      </div>
    </div>
  )
}

export default Sidebar