export default function InputField({ label, unit, name, value, onChange, min, max, placeholder, hint }) {
  return (
    <div className="field-group">
      <label className="field-label">
        {label}
        <span className="field-unit">{unit}</span>
      </label>
      <input
        type="number"
        className="field-input"
        name={name}
        value={value}
        onChange={onChange}
        min={min}
        max={max}
        step="any"
        placeholder={placeholder || `${min} – ${max}`}
        autoComplete="off"
      />
      {hint && <span className="field-hint">{hint}</span>}
    </div>
  );
}
