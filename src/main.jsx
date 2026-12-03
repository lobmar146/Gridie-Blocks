import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'
import { BrowserRouter, HashRouter } from 'react-router-dom'

// En la web (http/https) las rutas van sin "#": /Ejercicio1. La app de escritorio se abre
// desde app://gridie/index.html, donde no hay servidor que devuelva la app en cada ruta,
// así que ahí sigue con HashRouter (/#/Ejercicio1). Ver también index.html.
const enLaWeb = /^https?:$/.test(window.location.protocol)
const Router = enLaWeb ? BrowserRouter : HashRouter

ReactDOM.createRoot(document.getElementById('root')).render(
  <Router>
    <App />
  </Router>
)
