import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import warnings
warnings.filterwarnings("ignore")

def generate_synthetic_data(n_samples=6000, random_state=42):
    rng = np.random.RandomState(random_state)
    spc = n_samples // 3

    def add_noise(arr, scale=0.08):
        return arr + rng.normal(0, scale * np.abs(arr).mean(), arr.shape)

    # Low stress — wider std to create realistic overlap with moderate
    low_hr   = rng.normal(68,  9,  spc).clip(50, 90)
    low_hrv  = rng.normal(70,  14, spc).clip(40, 120)
    low_gsr  = rng.normal(2.5, 0.9,spc).clip(0.5, 7)
    low_spo2 = rng.normal(98,  1.0,spc).clip(95, 100)
    low_rr   = rng.normal(14,  2.5,spc).clip(9,  22)
    low_sbp  = rng.normal(115, 10, spc).clip(90, 138)
    low_dbp  = rng.normal(75,  7,  spc).clip(58, 92)

    # Moderate stress — overlaps with both low and high
    mod_hr   = rng.normal(85,  10, spc).clip(68, 110)
    mod_hrv  = rng.normal(45,  12, spc).clip(22, 72)
    mod_gsr  = rng.normal(7,   2.0,spc).clip(3,  14)
    mod_spo2 = rng.normal(97,  1.2,spc).clip(93, 99)
    mod_rr   = rng.normal(19,  3,  spc).clip(14, 28)
    mod_sbp  = rng.normal(130, 10, spc).clip(112,155)
    mod_dbp  = rng.normal(85,  8,  spc).clip(72, 104)

    # High stress — wider std to overlap with moderate
    hi_hr   = rng.normal(105, 12, spc).clip(86, 150)
    hi_hrv  = rng.normal(22,  8,  spc).clip(8,  42)
    hi_gsr  = rng.normal(14,  3.0,spc).clip(6,  20)
    hi_spo2 = rng.normal(95,  1.5,spc).clip(87, 98)
    hi_rr   = rng.normal(26,  4,  spc).clip(18, 40)
    hi_sbp  = rng.normal(152, 12, spc).clip(130,192)
    hi_dbp  = rng.normal(98,  9,  spc).clip(84, 128)

    X_low = np.column_stack([low_hr,low_hrv,low_gsr,low_spo2,low_rr,low_sbp,low_dbp])
    X_mod = np.column_stack([mod_hr,mod_hrv,mod_gsr,mod_spo2,mod_rr,mod_sbp,mod_dbp])
    X_hi  = np.column_stack([hi_hr, hi_hrv, hi_gsr, hi_spo2, hi_rr, hi_sbp, hi_dbp])

    X = np.vstack([X_low, X_mod, X_hi])
    X = add_noise(X)
    y = np.array([0]*spc + [1]*spc + [2]*spc)

    idx = rng.permutation(len(y))
    return X[idx], y[idx]


print("Generating dataset...")
X, y = generate_synthetic_data(n_samples=6000)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s  = scaler.transform(X_test)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

models = {
    "Decision Tree":          DecisionTreeClassifier(random_state=42),
    "K-Nearest Neighbours":   KNeighborsClassifier(n_neighbors=5),
    "Random Forest":          RandomForestClassifier(
                                  n_estimators=200, max_depth=12,
                                  min_samples_split=4, min_samples_leaf=2,
                                  max_features="sqrt", class_weight="balanced",
                                  random_state=42, n_jobs=-1
                              ),
}

print("\n" + "="*60)
print("  MODEL COMPARISON — 5-FOLD STRATIFIED CROSS-VALIDATION")
print("="*60)

for name, clf in models.items():
    cv_scores = cross_val_score(clf, X_train_s, y_train, cv=cv, scoring="accuracy")
    clf.fit(X_train_s, y_train)
    y_pred   = clf.predict(X_test_s)
    test_acc = accuracy_score(y_test, y_pred)
    print(f"\n  {name}")
    print(f"  CV Folds : {[round(s*100,1) for s in cv_scores]}")
    print(f"  CV Mean  : {cv_scores.mean()*100:.1f}% ± {cv_scores.std()*100:.1f}%")
    print(f"  Test Acc : {test_acc*100:.1f}%")

print("\n" + "="*60)
print("  RANDOM FOREST — DETAILED REPORT")
print("="*60)
rf = models["Random Forest"]
y_pred_rf = rf.predict(X_test_s)
print(classification_report(y_test, y_pred_rf,
      target_names=["Low Stress","Moderate Stress","High Stress"]))
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred_rf))

features = ["Heart Rate","HRV","GSR","SpO2","Respiration Rate","Systolic BP","Diastolic BP"]
print("\nFeature Importances:")
for f,imp in sorted(zip(features, rf.feature_importances_), key=lambda x:-x[1]):
    print(f"  {f:<22} {imp*100:.1f}%")

joblib.dump(rf, "stress_model.pkl")
joblib.dump(scaler, "scaler.pkl")
print("\nModel saved → stress_model.pkl")
print("Scaler saved → scaler.pkl")
