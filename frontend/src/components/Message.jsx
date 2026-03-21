import React from 'react'
import { motion } from 'framer-motion'
import { User, Bot, Brain, AlertCircle } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import '../styles/components/Message.css'

const Message = ({ message }) => {
  const isUser = message.role === 'user'
  const isError = message.content?.includes('error') || message.isError

  return (
    <motion.div
      initial={{ opacity: 0, y: 20, scale: 0.95 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      transition={{ duration: 0.3 }}
      className={`message-container ${isUser ? 'user' : 'ai'} ${isError ? 'error' : ''}`}
    >
      <div className="message-wrapper">
        {/* Avatar */}
        <div className="message-avatar">
          {isUser ? <User size={18} /> : isError ? <AlertCircle size={18} /> : <Bot size={18} />}
        </div>

        {/* Message Bubble */}
        <div className="message-bubble">
          {isError && (
            <div className="error-icon">
              <AlertCircle size={12} />
              <span>Connection Error</span>
            </div>
          )}
          
          <div className="message-content">
            <ReactMarkdown>{message.content}</ReactMarkdown>
          </div>
          
          {/* Memory indicator for AI messages */}
          {!isUser && !isError && message.memoriesUsed && (
            <div className="memory-badge">
              <Brain size={10} />
              <span>Retrieved {message.memoriesUsed} memories from Endee</span>
            </div>
          )}
          
          <div className="message-timestamp">
            {new Date(message.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
          </div>
        </div>
      </div>
    </motion.div>
  )
}

export default Message