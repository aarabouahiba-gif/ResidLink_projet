import { HashRouter as Router, Routes, Route, Navigate } from "react-router-dom"
import { Connexion } from "./pages/Connexion"
import { Inscription } from "./pages/Inscription"
import { Homepage } from "./pages/Homepage"
import { Annonces } from "./pages/Annonces"
import { Logement } from "./pages/Logement"
import { Profil } from "./pages/Profil"
import { Collocation } from "./pages/Collocation"
import { Modal } from "./pages/Modal"

// ✅ Composant qui protège les routes
function PrivateRoute({ children }) {
  const token = localStorage.getItem("access_token")
  return token ? children : <Navigate to="/" />
}

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Connexion />} />
        <Route path="/Inscription" element={<Inscription />} />
        <Route path="/Homepage" element={<Homepage />} />
        <Route path="/Logement" element={<Logement />} />
        <Route path="/Collocation" element={<Collocation />} />
        <Route path="/Modal" element={<Modal />} />

        {/* Routes protégées — redirige vers / si pas connecté */}
        <Route path="/Annonces" element={
          <PrivateRoute><Annonces /></PrivateRoute>
        } />
        <Route path="/Profil" element={
          <PrivateRoute><Profil /></PrivateRoute>
        } />
      </Routes>
    </Router>
  )
}

export default App