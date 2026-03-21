import React, { useEffect, useRef } from 'react'
import { motion } from 'framer-motion'
import { Bot } from 'lucide-react'
import '../styles/components/TypingIndicator.css'

const TypingIndicator = () => {
  const avatarRef = useRef(null)

  useEffect(() => {
    // Add ripple effect on mount
    if (avatarRef.current) {
      const ripple = document.createElement('div')
      ripple.className = 'avatar-ripple'
      avatarRef.current.appendChild(ripple)
      setTimeout(() => ripple.remove(), 1000)
    }
  }, [])

  return (
    <div className="typing-indicator">
      <div className="typing-wrapper">
        <div className="typing-avatar" ref={avatarRef}>
          <Bot size={18} />
        </div>
        <div className="typing-bubble">
          <div className="typing-dots">
            <div className="typing-dot" />
            <div className="typing-dot" />
            <div className="typing-dot" />
          </div>
          <p className="typing-text">Searching Endee memory...</p>
        </div>
      </div>
    </div>
  )
}

export default TypingIndicator