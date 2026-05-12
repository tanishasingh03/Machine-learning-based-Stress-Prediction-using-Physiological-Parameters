export default function ResultPanel({ result }) {
  if (!result) {
    return (
      <div className="result-panel">
        <div className="result-empty">
          <div className="big-icon">🫀</div>
          <p>Enter your physiological parameters and click Analyze to see your stress prediction.</p>
        </div>
      </div>
    );
  }

  const colorClass = result.stress_level.toLowerCase();

  return (
    <div className="result-panel fade-in">
      {/* ── Stress Badge ───────────────────── */}
      <div className={`stress-badge ${colorClass}`}>
        <div className="stress-sub">Predicted Stress Level</div>
        <div className={`stress-label ${colorClass}`}>{result.stress_level}</div>
        <span className="confidence-tag">{result.confidence}% confidence</span>
      </div>

      {/* ── Probability Bars ───────────────── */}
      <div className="prob-section">
        <h4>Class Probabilities</h4>
        {Object.entries(result.probabilities).map(([label, pct]) => (
          <div className="prob-bar-row" key={label}>
            <span className="prob-bar-label">{label}</span>
            <div className="prob-bar-track">
              <div
                className={`prob-bar-fill ${label.toLowerCase()}`}
                style={{ width: `${pct}%` }}
              />
            </div>
            <span className="prob-val">{pct}%</span>
          </div>
        ))}
      </div>

      {/* ── Feature Importance ─────────────── */}
      <div className="imp-section">
        <h4>Feature Importance</h4>
        {result.feature_importances.map((item) => (
          <div className="imp-row" key={item.feature}>
            <span className="imp-name" title={item.feature}>{item.feature}</span>
            <div className="imp-track">
              <div className="imp-fill" style={{ width: `${item.importance}%` }} />
            </div>
            <span className="imp-pct">{item.importance}%</span>
          </div>
        ))}
      </div>

      {/* ── Recommendations ────────────────── */}
      <div className="reco-section">
        <h4>Recommendations</h4>
        <ul className="reco-list">
          {result.recommendations.map((tip, i) => (
            <li className="reco-item" key={i}>
              <div className="reco-dot" />
              {tip}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
