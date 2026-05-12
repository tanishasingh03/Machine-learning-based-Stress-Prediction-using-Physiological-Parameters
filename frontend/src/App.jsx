import { useState } from "react";
import Navbar from "./components/Navbar";
import PredictionPage from "./pages/PredictionPage";
import AboutPage from "./pages/AboutPage";
import "./index.css";

export default function App() {
  const [page, setPage] = useState("predict");

  return (
    <div className="app-shell">
      <Navbar page={page} setPage={setPage} />
      <main className="main-content">
        {page === "predict" ? <PredictionPage /> : <AboutPage />}
      </main>
    </div>
  );
}
