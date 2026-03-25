# 🔐 AI Access Control System - Research Platform

A modern research platform for comparing rule-based and AI-powered access control decisions using Decision Tree models.

## 🎯 Features

✅ **Modern, Responsive UI** - Beautiful gradient design with dark/light mode support  
✅ **Real-time Predictions** - Check access decisions instantly  
✅ **Decision Explainability** - View which features influence AI decisions  
✅ **Model Management** - Train, evaluate, and track model versions  
✅ **Data Management** - Import datasets, view recent samples  
✅ **Rule-based Baseline** - Compare AI decisions against rule-based approach  
✅ **RESTful API** - Complete FastAPI backend with SQLModel ORM  

---

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────┐
│           🖥️  Frontend (HTML5 + Modern CSS)         │
│  - Responsive Grid Layout                           │
│  - Real-time Result Display                         │
│  - Tabbed Interface for Data Management             │
└─────────────────┬─────────────────────────────────┘
                  │ (HTTP/REST)
┌─────────────────▼─────────────────────────────────┐
│         🚀 Backend (FastAPI)                       │
│  /api/data        - Store & retrieve samples      │
│  /api/predict     - Real-time predictions         │
│  /api/train       - Train new models              │
│  /api/model/status - Get model metrics            │
└─────────────────┬─────────────────────────────────┘
                  │
        ┌─────────┴──────────┬──────────┐
        │                    │          │
    ┌───▼────┐        ┌──────▼──┐  ┌───▼────┐
    │  DB    │        │ ML      │  │ Rules  │
    │(SQLite)│        │Pipeline │  │Engine  │
    │        │        │(DecTree)│  │        │
    └────────┘        └─────────┘  └────────┘
```

---

## 🚀 Quick Start

### 1. Installation

```bash
cd ai_access_control
pip install -r requirements.txt
```

### 2. Load Dataset (Optional)

```bash
# Load the provided dataset (10,000 samples)
python load_dataset.py "c:\path\to\request_access_dataset_10000_raw_text.csv"

# Or load with limit
python load_dataset.py "c:\path\to\dataset.csv" 1000
```

### 3. Start Server

```bash
python -m uvicorn ai_access_control.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Open in Browser

```
http://localhost:8000/
```

---

## 📋 API Reference

### POST /api/predict
Check access for a request and get rule-based + AI decisions

**Request:**
```json
{
  "role": "user",
  "endpoint": "/user/data",
  "method": "GET",
  "frequency": 15,
  "session_state": "valid"
}
```

**Response:**
```json
{
  "rule_decision": "allow",
  "ai": {
    "ai_decision": "allow",
    "ai_probability": 0.95,
    "explanation": {
      "top_features": [
        {"feature": "role_user", "importance": 0.45},
        {"feature": "session_state_valid", "importance": 0.30}
      ]
    }
  }
}
```

### POST /api/data
Save a request sample with optional true label (for training)

**Request:**
```json
{
  "role": "admin",
  "endpoint": "/admin",
  "method": "POST",
  "frequency": 25,
  "session_state": "valid",
  "true_label": "allow"
}
```

### POST /api/train
Train a new Decision Tree model using labeled samples

**Response:**
```json
{
  "version": "v1",
  "metrics": {
    "accuracy": 0.89,
    "precision": 0.91,
    "recall": 0.85,
    "f1_score": 0.88
  }
}
```

### GET /api/model/status
Get current model status and metrics

**Response:**
```json
{
  "status": "ready",
  "model": {
    "version": "v1",
    "trained_at": "2026-02-25T10:30:00",
    "metrics": {
      "accuracy": 0.89,
      "precision": 0.91,
      "recall": 0.85
    }
  }
}
```

### GET /api/data?limit=10
Get recent samples from database

---

## 🎨 UI Components

### Main Dashboard
- **Left Panel**: Input form with dropdowns for predefined values
- **Right Panel**: Real-time decision results with badges
- **Model Management**: Tabbed interface for training and data exploration

### Decision Badges
- 🟢 **allow** - Access granted (green)
- 🔴 **deny** - Access denied (red)
- ⚪ **neutral** - Rule/AI indicators (gray)

### Result Display
- Rule-based decision
- AI decision with confidence score
- Top influencing features with importance scores

---

## 📂 Project Structure

```
ai_access_control/
├── main.py                    # FastAPI app & endpoints
├── models.py                  # SQLModel definitions
├── db.py                      # Database initialization
├── rule_engine.py             # Rule-based decision logic
├── ml_pipeline.py             # Decision Tree training & prediction
├── load_dataset.py            # Dataset import utility
├── requirements.txt           # Python dependencies
├── static/
│   └── index.html            # Modern responsive UI
├── tests/
│   ├── test_api.py
│   └── test_ml_pipeline.py
└── README.md
```

---

## 🧠 ML Pipeline Details

### Features
- `role` - User role (admin, user, guest)
- `endpoint` - API endpoint path
- `method` - HTTP method (GET, POST, PUT, DELETE)
- `frequency` - Request frequency (1-50)
- `session_state` - Session state (valid, expired, missing)

### Processing
1. **Encoding**: Categorical features → OneHotEncoder
2. **Training**: Decision Tree Classifier with max_depth=10
3. **Evaluation**: Accuracy, Precision, Recall, F1-Score
4. **Explainability**: Feature importance extraction

### Model Selection
Decision Tree chosen for:
- ✅ High interpretability
- ✅ Feature importance extraction
- ✅ Fast inference
- ✅ No scaling required
- ✅ Handles categorical data natively

---

## 🎓 Research Use Cases

### 1. Benchmark Comparison
Compare AI decisions against rule-based baseline to measure improvement

### 2. Feature Analysis
Identify which features most influence access decisions

### 3. Model Evaluation
Track accuracy metrics across model versions

### 4. Decision Tracing
Understand why specific access decisions were made

---

## ⚙️ Configuration

### Database
Default: SQLite (`access_control.db`)

To change, modify in `db.py`:
```python
DATABASE_URL = "sqlite:///access_control.db"
```

### Model Parameters
Edit in `ml_pipeline.py`:
```python
TREE_MAX_DEPTH = 10
TREE_MIN_SAMPLES_SPLIT = 2
TREE_MIN_SAMPLES_LEAF = 1
```

---

## 🔍 Example Workflow

### Step 1: Load Data
```bash
python load_dataset.py "dataset.csv"
```

### Step 2: Train Model
- Navigate to "Model Management" → "Training" tab
- Click "🚀 Train New Model"
- Wait for training to complete

### Step 3: Make Predictions
- Enter request parameters
- Click "🔍 Check Access"
- Compare rule-based vs AI decisions

### Step 4: Analyze Results
- View decision badges
- Check influencing features
- Refine rules based on findings

---

## 📊 Sample Data Format

```csv
created_at,role,endpoint,method,request_frequency,session_state,label
2025-12-08 07:40:43,guest,/admin,POST,25,expired,deny
2025-08-28 07:40:43,user,/admin,POST,15,expired,deny
2025-09-11 07:40:43,user,/user/profile,PUT,20,valid,allow
```

---

## 🛠️ Development

### Run Tests
```bash
pytest tests/
```

### Check Lint
```bash
flake8 ai_access_control/
```

### Format Code
```bash
black ai_access_control/
```

---

## 📝 Notes

- System is designed for **research and academic purposes**
- Not intended for production use without additional security hardening
- All decisions are based on request parameters only
- Rule-based decisions use hardcoded logic (see `rule_engine.py`)

---

## 🤝 Contributing

For research improvements or feature additions, please:
1. Create a feature branch
2. Implement changes
3. Add tests
4. Submit pull request

---

## 📄 License

Research Platform - MIT License

---

## 🎯 Next Steps

- [ ] Add user authentication
- [ ] Implement model versioning & rollback
- [ ] Add data visualization dashboard
- [ ] Create API documentation (Swagger)
- [ ] Add audit logging
- [ ] Implement A/B testing framework

---

**Last Updated**: February 25, 2026  
**Version**: 1.0 (Beta)
