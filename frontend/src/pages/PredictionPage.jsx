import { useState } from "react";
import InputField from "../components/InputField";
import ResultPanel from "../components/ResultPanel";

const API = "http://localhost:5000/api";

const FIELDS = [
  {
    name: "heart_rate",
    label: "Heart Rate",
    unit: "bpm",
    min: 40,
    max: 180,
    hint: "Normal resting: 60 – 80 bpm",
  },
  {
    name: "hrv",
    label: "Heart Rate Variability (RMSSD)",
    unit: "ms",
    min: 10,
    max: 120,
    hint: "Higher HRV = lower stress",
  },
  {
    name: "gsr",
    label: "Skin Conductance (GSR)",
    unit: "µS",
    min: 0.1,
    max: 20,
    hint: "Galvanic skin response — rises with arousal",
  },
  {
    name: "spo2",
    label: "Blood Oxygen Saturation",
    unit: "%",
    min: 85,
    max: 100,
    hint: "Normal: 95 – 100%",
  },
  {
    name: "respiration_rate",
    label: "Respiration Rate",
    unit: "br/min",
    min: 8,
    max: 40,
    hint: "Normal: 12 – 20 breaths per minute",
  },
  {
    name: "systolic_bp",
    label: "Systolic Blood Pressure",
    unit: "mmHg",
    min: 80,
    max: 200,
    hint: "Normal: ~120 mmHg",
  },
  {
    name: "diastolic_bp",
    label: "Diastolic Blood Pressure",
    unit: "mmHg",
    min: 50,
    max: 130,
    hint: "Normal: ~80 mmHg",
  },
];

const EMPTY = Object.fromEntries(FIELDS.map((f) => [f.name, ""]));

export default function PredictionPage() {
  const [values, setValues] = useState(EMPTY);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleChange = (e) => {
    setValues((v) => ({ ...v, [e.target.name]: e.target.value }));
    setError("");
  };

  const handleSubmit = async () => {
    const missing = FIELDS.filter((f) => values[f.name] === "").map((f) => f.label);
    if (missing.length) {
      setError(`Please fill in: ${missing.join(", ")}`);
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const res = await fetch(`${API}/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(values),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Prediction failed");
      setResult(data);
    } catch (err) {
      setError(
        err.message.includes("fetch")
          ? "Cannot reach the backend. Make sure Flask is running on port 5000."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setValues(EMPTY);
    setResult(null);
    setError("");
  };

  const fillSample = (type) => {
    const samples = {
      low:  { heart_rate: 68, hrv: 72, gsr: 2.4, spo2: 98, respiration_rate: 14, systolic_bp: 115, diastolic_bp: 74 },
      mod:  { heart_rate: 86, hrv: 44, gsr: 7.2, spo2: 97, respiration_rate: 19, systolic_bp: 131, diastolic_bp: 86 },
      high: { heart_rate: 108, hrv: 20, gsr: 14.5, spo2: 94, respiration_rate: 27, systolic_bp: 155, diastolic_bp: 99 },
    };
    const s = samples[type];
    setValues(Object.fromEntries(Object.entries(s).map(([k, v]) => [k, String(v)])));
    setResult(null);
    setError("");
  };

  return (
    <div>
      <div className="page-header">
        <div className="eyebrow">ML-Based Classification</div>
        <h1>Physiological <span>Stress Predictor</span></h1>
        <p>
          Enter seven real-time physiological signals to classify your current
          stress level using a trained Random Forest model.
        </p>
      </div>

      {/* Sample data buttons */}
      <div style={{ display: "flex", gap: "8px", justifyContent: "center", marginBottom: "2rem", flexWrap: "wrap" }}>
        <span style={{ fontSize: "0.78rem", color: "var(--text-muted)", alignSelf: "center" }}>Quick fill:</span>
        {[["low", "🟢 Low Stress"], ["mod", "🟡 Moderate"], ["high", "🔴 High Stress"]].map(([k, label]) => (
          <button
            key={k}
            onClick={() => fillSample(k)}
            style={{
              background: "var(--bg-card)",
              border: "0.5px solid var(--border)",
              borderRadius: "8px",
              padding: "5px 14px",
              color: "var(--text-secondary)",
              fontSize: "0.8rem",
              cursor: "pointer",
              fontFamily: "var(--font-body)",
              transition: "all 0.15s",
            }}
            onMouseEnter={(e) => e.currentTarget.style.borderColor = "var(--border-glow)"}
            onMouseLeave={(e) => e.currentTarget.style.borderColor = "var(--border)"}
          >
            {label}
          </button>
        ))}
      </div>

      <div className="prediction-layout">
        {/* ── Input Form ─────────────────────── */}
        <div className="form-card">
          <div className="form-card-title">
            <div className="icon">📋</div>
            Physiological Parameters
          </div>
          <div className="form-grid">
            {FIELDS.map((f) => (
              <InputField
                key={f.name}
                {...f}
                value={values[f.name]}
                onChange={handleChange}
              />
            ))}
          </div>

          {error && <div className="error-banner">{error}</div>}

          <button
            className="submit-btn"
            onClick={handleSubmit}
            disabled={loading}
          >
            {loading && <span className="spinner" />}
            {loading ? "Analyzing..." : "Analyze Stress Level →"}
          </button>

          <button
            onClick={handleReset}
            style={{
              width: "100%",
              marginTop: "10px",
              padding: "0.6rem",
              background: "none",
              border: "0.5px solid var(--border)",
              borderRadius: "var(--radius-md)",
              color: "var(--text-muted)",
              cursor: "pointer",
              fontSize: "0.82rem",
              fontFamily: "var(--font-body)",
              transition: "all 0.15s",
            }}
            onMouseEnter={(e) => e.currentTarget.style.color = "var(--text-secondary)"}
            onMouseLeave={(e) => e.currentTarget.style.color = "var(--text-muted)"}
          >
            Reset
          </button>
        </div>

        {/* ── Result Panel ────────────────────── */}
        <ResultPanel result={result} />
      </div>
    </div>
  );
}
