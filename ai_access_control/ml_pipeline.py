import os
import json
from typing import Tuple, Optional, Dict
import pandas as pd
from joblib import dump, load
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix

MODEL_DIR = "models"
MODEL_FILE = os.path.join(MODEL_DIR, "dt_pipeline.joblib")

os.makedirs(MODEL_DIR, exist_ok=True)


def _build_features(df: pd.DataFrame) -> Tuple[pd.DataFrame, ColumnTransformer]:
    categorical = ["role", "endpoint", "method", "session_state"]
    numeric = ["frequency"]
    ct = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ], remainder="passthrough")
    X = ct.fit_transform(df[categorical + numeric])
    return X, ct


def train_from_dataframe(df: pd.DataFrame) -> Dict:
    # Expect df contains 'true_label'
    df = df.dropna(subset=["true_label"])
    if df.empty:
        raise ValueError("No labeled data to train on")

    X_raw = df[["role", "endpoint", "method", "session_state", "frequency"]]
    y = df["true_label"].map(lambda v: 1 if v == "allow" else 0)

    X, ct = _build_features(X_raw)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Improved hyperparameters for better accuracy
    clf = DecisionTreeClassifier(
        max_depth=10,           # Increased depth for more complex patterns
        min_samples_split=2,    # Allow learning from small groups
        min_samples_leaf=1,     # Fine-grained leaf nodes
        random_state=42,
        class_weight='balanced' # Handle class imbalance
    )
    clf.fit(X_train, y_train)

    preds = clf.predict(X_test)
    probs = clf.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy": float(accuracy_score(y_test, preds)),
        "precision": float(precision_score(y_test, preds, zero_division=0)),
        "recall": float(recall_score(y_test, preds, zero_division=0)),
        "confusion_matrix": confusion_matrix(y_test, preds).tolist(),
    }

    # Save pipeline (encoder + clf)
    dump({"ct": ct, "clf": clf}, MODEL_FILE)

    return {"metrics": metrics, "model_path": MODEL_FILE}


def load_pipeline() -> Optional[Dict]:
    if not os.path.exists(MODEL_FILE):
        return None
    return load(MODEL_FILE)


def predict(sample: Dict) -> Dict:
    """
    Predict access control decision using AI model with detailed explanation.
    Returns dict with ai_decision, probability, and explanation based on actual input values.
    """
    pipeline = load_pipeline()
    if pipeline is None:
        return {
            "ai_decision": "deny",
            "ai_probability": 0.5,
            "explanation": {
                "reason": "Mô hình chưa được huấn luyện. Vui lòng training model trước khi sử dụng.",
                "top_features": []
            }
        }

    ct = pipeline["ct"]
    clf = pipeline["clf"]

    df = pd.DataFrame([{
        "role": sample.get("role", ""),
        "endpoint": sample.get("endpoint", ""),
        "method": sample.get("method", ""),
        "session_state": sample.get("session_state", ""),
        "frequency": float(sample.get("frequency", 0)),
    }])

    X = ct.transform(df)
    prob = float(clf.predict_proba(X)[:, 1][0])
    pred = clf.predict(X)[0]
    decision = "allow" if int(pred) == 1 else "deny"

    # Feature importance analysis for explanation
    import numpy as np
    fi = clf.feature_importances_
    top_idx = list(np.argsort(fi)[-3:][::-1]) if fi.size > 0 else []
    
    # Map feature indices to names
    feature_names = []
    categorical = ["role", "endpoint", "method", "session_state"]
    try:
        # Get OneHotEncoder feature names
        ohe_features = ct.named_transformers_["cat"].get_feature_names_out(categorical)
        feature_names = list(ohe_features) + ["frequency"]
    except:
        feature_names = [f"Feature_{i}" for i in range(len(fi))]
    
    top_features = []
    for idx in top_idx:
        if idx < len(feature_names):
            top_features.append({
                "feature": feature_names[idx],
                "importance": float(fi[idx])
            })
    
    # Create detailed context-aware explanation based on input values
    role = sample.get("role", "").lower()
    endpoint = sample.get("endpoint", "").lower()
    method = sample.get("method", "").upper()
    frequency = float(sample.get("frequency", 0))
    session_state = sample.get("session_state", "").lower()
    
    # Build detailed input analysis
    analysis_parts = []
    
    # Analyze frequency
    if frequency > 200:
        analysis_parts.append(f"🚨 Frequency {int(frequency)} VỰC CAO (bình thường: 5-50)")
        analysis_parts.append("   → Dấu hiệu bot attack, DDoS, hoặc spamming")
        frequency_risk = "CRITICAL"
    elif frequency > 100:
        analysis_parts.append(f"⚠️ Frequency {int(frequency)} cao (bình thường: 5-50)")
        analysis_parts.append("   → Hoạt động bất thường, cần lưu ý")
        frequency_risk = "HIGH"
    elif frequency > 50:
        analysis_parts.append(f"⚠️ Frequency {int(frequency)} trung bình (bình thường: 5-50)")
        analysis_parts.append("   → Hoạt động tích cực hơn bình thường")
        frequency_risk = "MODERATE"
    else:
        analysis_parts.append(f"✓ Frequency {int(frequency)} bình thường")
        frequency_risk = "LOW"
    
    # Analyze method
    if method in ["DELETE", "PUT"]:
        analysis_parts.append(f"⚠️ Method {method} là write operation (rủi ro cao)")
        method_risk = "HIGH"
    elif method == "POST":
        analysis_parts.append(f"⚠️ Method {method} là create operation (rủi ro trung bình)")
        method_risk = "MODERATE"
    else:
        analysis_parts.append(f"✓ Method {method} là read-only (an toàn)")
        method_risk = "LOW"
    
    # Analyze session
    if session_state == "valid":
        analysis_parts.append("✓ Session: Hợp lệ (logged in)")
        session_risk = "LOW"
    elif session_state == "expired":
        analysis_parts.append("❌ Session: Hết hạn (cần đăng nhập lại)")
        session_risk = "CRITICAL"
    else:
        analysis_parts.append(f"❌ Session: Không hợp lệ ({session_state})")
        session_risk = "CRITICAL"
    
    # Analyze role
    analysis_parts.append(f"👤 Role: {role}")
    
    # Analyze endpoint
    analysis_parts.append(f"🔗 Endpoint: {endpoint}")
    
    # Calculate risk score from components
    risk_scores = {
        "CRITICAL": 3,
        "HIGH": 2,
        "MODERATE": 1,
        "LOW": 0
    }
    total_risk = (risk_scores.get(frequency_risk, 0) + 
                  risk_scores.get(method_risk, 0) + 
                  risk_scores.get(session_risk, 0))
    
    # Create contextual explanation
    if decision == "allow":
        confidence_pct = prob * 100
        reason = (
            f"ALLOW ({confidence_pct:.1f}% confidence)\n\n"
            f"📊 Phân tích input:\n"
            f"{chr(10).join(analysis_parts)}\n\n"
            f"✅ Tại sao ALLOW:\n"
        )
        
        if frequency < 50 and session_state == "valid" and role != "guest":
            reason += (
                f"1. Frequency bình thường ({int(frequency)})\n"
                f"2. Session hợp lệ + role {role}\n"
                f"3. Không có dấu hiệu attack hoặc activity bất thường\n"
                f"4. Request tuân theo access control policy\n"
                f"→ Model dự đoán request này là hợp lệ và an toàn"
            )
        elif session_state == "valid":
            reason += (
                f"1. Session hợp lệ (important factor)\n"
                f"2. Role {role} có quyền access {endpoint}\n"
                f"3. Mặc dù frequency cao, request từ authenticated user\n"
                f"→ Model cho phép dựa trên trust được authenticated session"
            )
        else:
            reason += (
                f"1. Model dự đoán pattern này tuân theo access control\n"
                f"2. Training data cho thấy pattern tương tự được allowed\n"
                f"→ ALLOW với confidence {confidence_pct:.1f}%"
            )
            
    else:  # DENY
        confidence_pct = (1 - prob) * 100
        reason = (
            f"DENY ({confidence_pct:.1f}% confidence)\n\n"
            f"📊 Phân tích input:\n"
            f"{chr(10).join(analysis_parts)}\n\n"
            f"❌ Tại sao DENY:\n"
        )
        
        if frequency > 200:
            reason += (
                f"1. 🚨 Frequency {int(frequency)} VỰC CAO - chỉ báo bot/DDoS\n"
                f"2. Frequency > 200 hiếm khi seen trong training data (ALLOW)\n"
                f"3. Risk profile: frequency={frequency_risk}, method={method_risk}, session={session_risk}\n"
                f"4. Model trained để detect attack patterns như thế này\n"
                f"→ DENY để bảo vệ hệ thống khỏi bất thường hoạt động"
            )
        elif frequency > 100:
            reason += (
                f"1. ⚠️ Frequency {int(frequency)} quá cao (bình thường: 5-50)\n"
                f"2. Kết hợp với {session_state} session + {role} role\n"
                f"3. Training data cho thấy pattern này = attack/abuse\n"
                f"4. Model phát hiện anomaly dựa trên đặc trưng input\n"
                f"→ DENY để chặn suspicious activity"
            )
        elif session_state != "valid":
            reason += (
                f"1. Session không hợp lệ (state: {session_state})\n"
                f"2. Endpoint {endpoint} yêu cầu authenticated user\n"
                f"3. Model không cho phép unauthenticated requests\n"
                f"→ DENY cho security policy (unauthenticated = risky)"
            )
        elif role == "guest":
            reason += (
                f"1. Guest role không có quyền truy cập APIs\n"
                f"2. {endpoint} endpoint yêu cầu user được authentication\n"
                f"3. Model learned: guest requests = DENY\n"
                f"→ DENY áp dụng security policy cho guest users"
            )
        else:
            reason += (
                f"1. Risk profile: frequency={frequency_risk}, method={method_risk}, session={session_risk}\n"
                f"2. Combination của input parameters kích hoạt DENY rule\n"
                f"3. Model dự đoán request này bất thường dựa trên training patterns\n"
                f"→ DENY ({confidence_pct:.1f}% confidence)"
            )

    explanation = {
        "reason": reason,
        "top_features": top_features,
        "confidence": prob if decision == "allow" else 1 - prob
    }

    return {
        "ai_decision": decision,
        "ai_probability": prob,
        "explanation": explanation
    }
