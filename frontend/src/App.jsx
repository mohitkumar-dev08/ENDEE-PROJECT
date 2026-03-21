import React, { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import Chat from './components/Chat'
import Sidebar from './components/Sidebar'
import MemoryPanel from './components/MemoryPanel'
import { Brain, Menu, X } from 'lucide-react'
import './styles/index.css'

function App() {
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [memoryPanelOpen, setMemoryPanelOpen] = useState(false)
  const [isMobile, setIsMobile] = useState(false)

  useEffect(() => {
    const checkMobile = () => {
      setIsMobile(window.innerWidth < 768)
      if (window.innerWidth < 768) setSidebarOpen(false)
    }
    checkMobile()
    window.addEventListener('resize', checkMobile)
    return () => window.removeEventListener('resize', checkMobile)
  }, [])

  return (
    <div className="app-container">
      {/* Sidebar */}
      <AnimatePresence>
        {sidebarOpen && (
          <motion.div
            initial={{ x: -300 }}
            animate={{ x: 0 }}
            exit={{ x: -300 }}
            transition={{ type: 'spring', damping: 20 }}
            className={`sidebar-wrapper ${isMobile ? 'sidebar-mobile' : 'sidebar-desktop'}`}
          >
            <Sidebar onClose={() => setSidebarOpen(false)} />
          </motion.div>
        )}
      </AnimatePresence>

      {/* Main Content */}
      <div className="main-content">
        {/* Header */}
        <motion.header 
          initial={{ y: -100 }}
          animate={{ y: 0 }}
          className="app-header"
        >
          <div className="header-left">
            <button
              onClick={() => setSidebarOpen(!sidebarOpen)}
              className="menu-button"
            >
              {sidebarOpen ? <X size={20} /> : <Menu size={20} />}
            </button>
            
            <div className="logo-container">
              <div className="logo-glow" />
              <Brain className="logo-icon" />
              <div className="logo-text">
                <h1>Endee AI Agent</h1>
                <p>Powered by Vector Memory</p>
              </div>
            </div>
          </div>

          <button
            onClick={() => setMemoryPanelOpen(!memoryPanelOpen)}
            className="memory-button"
          >
            <Brain size={16} />
            <span>Memory</span>
          </button>
        </motion.header>

        {/* Chat Area */}
        <div className="chat-area">
          <Chat />
        </div>
      </div>

      {/* Memory Panel */}
      <AnimatePresence>
        {memoryPanelOpen && (
          <motion.div
            initial={{ x: 400 }}
            animate={{ x: 0 }}
            exit={{ x: 400 }}
            transition={{ type: 'spring', damping: 20 }}
            className={`memory-panel-wrapper ${isMobile ? 'memory-panel-mobile' : 'memory-panel-desktop'}`}
          >
            <MemoryPanel onClose={() => setMemoryPanelOpen(false)} />
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  )
}

export default App