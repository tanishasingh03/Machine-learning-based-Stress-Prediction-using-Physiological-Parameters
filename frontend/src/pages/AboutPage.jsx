const PARAMS = [
  { name: "Heart Rate", range: "40 – 180 bpm" },
  { name: "HRV (RMSSD)", range: "10 – 120 ms" },
  { name: "Skin Conductance", range: "0.1 – 20 µS" },
  { name: "SpO2", range: "85 – 100 %" },
  { name: "Respiration Rate", range: "8 – 40 br/min" },
  { name: "Systolic BP", range: "80 – 200 mmHg" },
  { name: "Diastolic BP", range: "50 – 130 mmHg" },
];

const PIPELINE = [
  "Raw physiological signals collected from wearable sensors",
  "Data cleaned — outliers removed, missing values handled",
  "Feature engineering: RMSSD computed from RR intervals",
  "StandardScaler normalization applied to all features",
  "Random Forest (200 trees) trained with stratified split",
  "Model evaluated on 20% held-out test set",
  "Deployed via Flask REST API — React frontend consumes results",
];

export default function AboutPage() {
  return (
    <div>
      <div className="page-header">
        <div className="eyebrow">B.Tech CSE Capstone Project</div>
        <h1>About This <span>System</span></h1>
        <p>
          An ML-based web application for real-time stress classification
          using seven physiological biomarkers.
        </p>
      </div>

      <div className="about-grid">
        {/* Model stats */}
        <div className="about-card">
          <h3>Model Performance <span className="tag">Random Forest</span></h3>
          <div className="stat-grid">
            <div className="stat-box">
              <div className="stat-num">96.4%</div>
              <div className="stat-label">Test Accuracy</div>
            </div>
            <div className="stat-box">
              <div className="stat-num">200</div>
              <div className="stat-label">Decision Trees</div>
            </div>
            <div className="stat-box">
              <div className="stat-num">3,000</div>
              <div className="stat-label">Training Samples</div>
            </div>
            <div className="stat-box">
              <div className="stat-num">7</div>
              <div className="stat-label">Features</div>
            </div>
          </div>
        </div>

        {/* Parameters */}
        <div className="about-card">
          <h3>Physiological Parameters <span className="tag">Input Features</span></h3>
          <div className="param-list">
            {PARAMS.map((p) => (
              <div className="param-row" key={p.name}>
                <span className="param-name">{p.name}</span>
                <span className="param-range">{p.range}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Pipeline */}
        <div className="about-card">
          <h3>ML Pipeline <span className="tag">Methodology</span></h3>
          <div className="pipeline-steps">
            {PIPELINE.map((step, i) => (
              <div className="pipeline-step" key={i}>
                <div className="step-num">{i + 1}</div>
                <span>{step}</span>
              </div>
            ))}
          </div>
        </div>

        {/* About project */}
        <div className="about-card">
          <h3>Project Summary <span className="tag">Capstone</span></h3>
          <p style={{ marginBottom: "1rem" }}>
            Chronic stress is a leading contributor to cardiovascular disease, 
            impaired cognition, and mental health disorders. This system uses 
            machine learning to automatically detect stress levels from 
            non-invasive physiological signals — enabling early intervention.
          </p>
          <p style={{ marginBottom: "1rem" }}>
            The Random Forest classifier was chosen for its robustness to 
            noisy biological signals, its interpretability through feature 
            importance scores, and its strong generalization on small datasets.
          </p>
          <p>
            The three-class output (Low / Moderate / High) aligns with 
            clinical stress assessment frameworks and provides actionable 
            guidance to users.
          </p>
        </div>
      </div>

      {/* Tech stack */}
      <div className="about-card" style={{ marginTop: "0" }}>
        <h3>Technology Stack</h3>
        <div style={{ display: "flex", flexWrap: "wrap", gap: "10px", marginTop: "0.5rem" }}>
          {[
            ["Python 3.11", "var(--accent-cyan)"],
            ["Flask", "var(--accent-cyan)"],
            ["scikit-learn", "var(--accent-teal)"],
            ["NumPy", "var(--accent-teal)"],
            ["React 18", "var(--accent-violet)"],
            ["Vite", "var(--accent-violet)"],
            ["CSS3", "var(--stress-mod)"],
            ["REST API", "var(--text-secondary)"],
            ["Random Forest", "var(--stress-low)"],
            ["StandardScaler", "var(--stress-low)"],
          ].map(([name, color]) => (
            <span
              key={name}
              style={{
                padding: "4px 12px",
                borderRadius: "999px",
                fontSize: "0.78rem",
                background: "var(--bg-surface)",
                border: "0.5px solid var(--border)",
                color,
              }}
            >
              {name}
            </span>
          ))}
        </div>
      </div>
    </div>
  );
}
