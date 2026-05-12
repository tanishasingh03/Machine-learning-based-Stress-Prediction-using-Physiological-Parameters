export default function Navbar({ page, setPage }) {
  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <div className="brand-dot" />
        <span className="brand-name">
          Stress<span>Sense</span>
        </span>
      </div>
      <div className="nav-links">
        <button
          className={`nav-btn ${page === "predict" ? "active" : ""}`}
          onClick={() => setPage("predict")}
        >
          Predict
        </button>
        {/* <button
          className={`nav-btn ${page === "about" ? "active" : ""}`}
          onClick={() => setPage("about")}
        >
          About
        </button> */}
      </div>
    </nav>
  );
}
