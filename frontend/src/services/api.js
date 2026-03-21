const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export const sendMessage = async (message) => {
  const response = await fetch(`${API_BASE}/api/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message })
  })
  
  if (!response.ok) {
    throw new Error('Failed to send message')
  }
  
  return response.json()
}

export const searchMemory = async (query) => {
  const response = await fetch(`${API_BASE}/api/memory/search?q=${encodeURIComponent(query)}`)
  
  if (!response.ok) {
    throw new Error('Failed to search memory')
  }
  
  return response.json()
}

export const getMemories = async () => {
  const response = await fetch(`${API_BASE}/api/memory/list`)
  return response.json()
}