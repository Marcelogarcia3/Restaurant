import React from 'react'
import Menu from './components/Menu'
import KDS from './components/KDS'

function App() {
  return (
    <div>
      <Menu />
      <hr className="border-t border-gray-300 my-8"/>
      <KDS />
    </div>
  )
}

export default App
