import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import joblib

def generate_synthetic_data(n_samples=3000, random_state=42):
    """
    Generate realistic synthetic physiological data for stress classification.

    Features:
        heart_rate       : bpm     (normal ~60-80)
        hrv              : ms      (RMSSD; higher = less stress)
        gsr              : µS      (higher = more stress)
        spo2             : %       (normal 95-100)
        respiration_rate : br/min  (normal 12-20)
        systolic_bp      : mmHg    (normal ~120)
        diastolic_bp     : mmHg    (normal ~80)

    Labels:
        0 = Low Stress
        1 = Moderate Stress
        2 = High Stress
    """
    rng = np.random.RandomState(random_state)
    samples_per_class = n_samples // 3

    def add_noise(arr, scale=0.05):
        return arr + rng.normal(0, scale * np.abs(arr).mean(), arr.shape)

    # ──────────────────────────────────────────
    # Low stress (class 0)
    # ──────────────────────────────────────────
    low_hr   = rng.normal(68, 6,  samples_per_class).clip(50, 85)
    low_hrv  = rng.normal(70, 12, samples_per_class).clip(45, 120)
    low_gsr  = rng.normal(2.5, 0.6, samples_per_class).clip(0.5, 5)
    low_spo2 = rng.normal(98, 0.8, samples_per_class).clip(96, 100)
    low_rr   = rng.normal(14, 2,  samples_per_class).clip(10, 18)
    low_sbp  = rng.normal(115, 7, samples_per_class).clip(95, 130)
    low_dbp  = rng.normal(75, 5,  samples_per_class).clip(60, 85)

    # ──────────────────────────────────────────
    # Moderate stress (class 1)
    # ──────────────────────────────────────────
    mod_hr   = rng.normal(85, 8,  samples_per_class).clip(72, 105)
    mod_hrv  = rng.normal(45, 10, samples_per_class).clip(25, 65)
    mod_gsr  = rng.normal(7,  1.5, samples_per_class).clip(4, 12)
    mod_spo2 = rng.normal(97, 1,  samples_per_class).clip(94, 99)
    mod_rr   = rng.normal(19, 2,  samples_per_class).clip(16, 25)
    mod_sbp  = rng.normal(130, 8, samples_per_class).clip(115, 150)
    mod_dbp  = rng.normal(85, 6,  samples_per_class).clip(75, 100)

    # ──────────────────────────────────────────
    # High stress (class 2)
    # ──────────────────────────────────────────
    hi_hr   = rng.normal(105, 10, samples_per_class).clip(90, 150)
    hi_hrv  = rng.normal(22, 6,  samples_per_class).clip(10, 38)
    hi_gsr  = rng.normal(14, 2.5, samples_per_class).clip(8, 20)
    hi_spo2 = rng.normal(95, 1.2, samples_per_class).clip(88, 97)
    hi_rr   = rng.normal(26, 3,  samples_per_class).clip(20, 38)
    hi_sbp  = rng.normal(152, 10, samples_per_class).clip(135, 190)
    hi_dbp  = rng.normal(98, 7,  samples_per_class).clip(88, 125)

    X_low  = np.column_stack([low_hr, low_hrv, low_gsr, low_spo2, low_rr, low_sbp, low_dbp])
    X_mod  = np.column_stack([mod_hr, mod_hrv, mod_gsr, mod_spo2, mod_rr, mod_sbp, mod_dbp])
    X_hi   = np.column_stack([hi_hr,  hi_hrv,  hi_gsr,  hi_spo2,  hi_rr,  hi_sbp,  hi_dbp])

    X = np.vstack([X_low, X_mod, X_hi])
    X = add_noise(X)
    y = np.array([0]*samples_per_class + [1]*samples_per_class + [2]*samples_per_class)

    shuffle = rng.permutation(len(y))
    return X[shuffle], y[shuffle]


def train_and_save_model(model_path="stress_model.pkl", scaler_path="scaler.pkl"):
    print("Generating synthetic physiological dataset...")
    X, y = generate_synthetic_data(n_samples=3000)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s  = scaler.transform(X_test)

    print("Training Random Forest classifier...")
    clf = RandomForestClassifier(
        n_estimators=200,
        max_depth=12,
        min_samples_split=4,
        min_samples_leaf=2,
        max_features="sqrt",
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )
    clf.fit(X_train_s, y_train)

    y_pred = clf.predict(X_test_s)
    acc = accuracy_score(y_test, y_pred)

    print(f"\nModel Accuracy: {acc:.4f} ({acc*100:.2f}%)")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred,
          target_names=["Low Stress", "Moderate Stress", "High Stress"]))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    joblib.dump(clf, model_path)
    joblib.dump(scaler, scaler_path)
    print(f"\nModel saved → {model_path}")
    print(f"Scaler saved → {scaler_path}")
    return clf, scaler


if __name__ == "__main__":
    train_and_save_model()
