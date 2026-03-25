# 🚀 AI Access Control - Setup & Usage Guide

## What's New

### ✨ Improved UX/UI Features

1. **Modern Design**
   - Beautiful gradient background (purple/blue)
   - Card-based layout with hover effects
   - Professional color scheme with badges
   - Fully responsive design (mobile, tablet, desktop)

2. **Better Form Inputs**
   - Dropdown selects for predefined values (role, endpoint, method, session_state)
   - Real-time form validation
   - Clear visual feedback on focus

3. **Enhanced Results Display**
   - Color-coded decision badges (green for allow, red for deny)
   - Feature importance visualization
   - Confidence scores for AI predictions
   - Side-by-side comparison of rule vs AI decisions

4. **Tabbed Interface**
   - Model Status - View current model metrics
   - Training - Train new models easily
   - Import Data - Upload CSV datasets directly
   - Recent Data - Browse recently stored samples

5. **Data Import**
   - Upload CSV files through the UI
   - Set optional row limit
   - Real-time import feedback
   - Automatic database integration

---

## Quick Start (5 Minutes)

### Step 1: Install Dependencies

```bash
cd d:\Information\ Technology\Tree\
pip install -r ai_access_control/requirements.txt
```

### Step 2: Start the Server

```bash
python -m uvicorn ai_access_control.main:app --reload --host 0.0.0.0 --port 8000
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 3: Open in Browser

Navigate to:
```
http://localhost:8000
```

You should see the beautiful new UI!

---

## How to Import Your Dataset

### Method 1: Using the UI (Recommended)

1. Click the **"Model Management"** card
2. Navigate to the **"Import Data"** tab
3. Click the file input and select your CSV
4. (Optional) Set a row limit
5. Click **"📥 Import"** button
6. Wait for confirmation message

### Method 2: Using Python Script

```bash
python ai_access_control/load_dataset.py "c:\path\to\dataset.csv"
```

### Method 3: Using Python Script with Limit

```bash
python ai_access_control/load_dataset.py "c:\path\to\dataset.csv" 1000
```

---

## CSV File Format

Your CSV must have these columns:

```csv
created_at,role,endpoint,method,frequency,session_state,label
2025-12-08 07:40:43,guest,/admin,POST,25,expired,deny
2025-08-28 07:40:43,user,/admin,POST,15,valid,deny
2025-09-11 07:40:43,user,/user/profile,PUT,20,valid,allow
```

### Column Descriptions

| Column | Type | Values | Notes |
|--------|------|--------|-------|
| `created_at` | datetime | ISO format | Optional, auto-filled if missing |
| `role` | string | admin, user, guest | Required |
| `endpoint` | string | /admin, /api/data, etc | Required |
| `method` | string | GET, POST, PUT, DELETE | Required |
| `frequency` | number | 1-50 | Request frequency per minute |
| `session_state` | string | valid, expired, missing | Required |
| `label` | string | allow, deny | Training labels (optional) |

---

## Using the Application

### 1. Make a Prediction

1. **Fill the form:**
   - Select User Role (admin/user/guest)
   - Select Endpoint (/admin, /api/data, etc)
   - Select HTTP Method
   - Enter Request Frequency
   - Select Session State

2. **Click "🔍 Check Access"**

3. **View Results:**
   - Rule-based decision
   - AI decision with confidence
   - Top influencing features

### 2. Save a Sample (for Training)

1. Fill the form as above
2. Select a "True Label" (allow/deny)
3. Click **"💾 Save Sample"**
4. Sample is saved to database

### 3. Train a Model

1. Go to **"Model Management"** → **"Training"** tab
2. Make sure you have labeled samples in DB
3. Click **"🚀 Train New Model"**
4. Wait for training to complete
5. View accuracy, precision, recall metrics

### 4. View Model Status

- Go to **"Model Status"** tab
- See current model version
- View metrics (accuracy, precision, recall)
- Check when it was trained

### 5. Browse Recent Data

- Go to **"Recent Data"** tab
- View table of recent samples
- See rule-based and AI decisions

---

## 📈 How to Improve Model Accuracy

### Strategy 1: Increase Training Data Volume

**Why it matters:**
```
Accuracy vs Sample Size relationship:

50 samples   → Accuracy ~75-80% (high variance, overfitting risk)
200 samples  → Accuracy ~82-85% (good balance)
500 samples  → Accuracy ~87-90% (very reliable)
1000+ samples → Accuracy 90-95% (excellent)

Rule: Need at least 20-30 samples per class
      So minimum = 40-60 total samples
      Recommended = 200-500 samples
```

**How to do it:**
1. **Collect more real access logs:**
   ```bash
   # Export from your production system
   # Format: role, endpoint, method, frequency, session_state, label
   # Get 300+ examples minimum
   ```

2. **Import into system:**
   - Go to "🎯 Data Management" → "Import Data" tab
   - Upload your CSV file
   - Click "📥 Import"
   - Train again: Click "🚀 Train New Model"

**Expected improvement:**
- 50 → 200 samples: +5-10% accuracy
- 200 → 500 samples: +3-5% accuracy
- 500 → 1000 samples: +2-3% accuracy

---

### Strategy 2: Ensure Balanced Data

**Problem - Imbalanced data:**
```
Your dataset:
  ALLOW: 45 samples (90%)  ← Too many
  DENY:  5 samples (10%)   ← Too few

Model learns:
  "Just predict ALLOW for everything" = 90% accuracy
  But catches 0% of deny cases (bad for security!)
```

**Solution - Aim for 50/50 balance:**
```
Ideal split:
  ALLOW: 100 samples (50%)
  DENY:  100 samples (50%)

Model forces to learn patterns in both classes
→ Better at detecting attacks (high recall)
→ More accurate overall
```

**How to check balance in your system:**
1. Go to "🎯 Data Management" → "Browse Data" tab
2. Count allow vs deny samples manually
3. If ratio > 80/20: **Collect more minority class**

**How to collect balanced data:**
```
Week 1: Collect legitimate ALLOW cases (normal traffic)
        - Regular users, valid sessions, normal frequency
        - 50+ samples
        
Week 2: Collect suspicious DENY cases (attack patterns)
        - High frequency requests (100+)
        - Invalid/expired sessions
        - Guest users trying admin endpoints
        - 50+ samples
        
Result: 50 allow + 50 deny = Perfect balance
```

**Expected improvement:**
- From 90/10 split to 50/50: +10-15% recall on DENY class
- Better security (catches actual threats)

---

### Strategy 3: Feature Engineering

**Analyze current feature importance:**

1. Train model with current features
2. Go to "🎯 Data Management" → "Model Status" tab
3. Note which features have high importance:
   ```
   session_state_valid: 78%  ← Already good
   frequency: 5%            ← Not helping much
   ```

**Ideas for new features:**

```
Current Features (5):
  - role (admin/user/guest)
  - endpoint (/admin, /api/data, etc)
  - method (GET, POST, DELETE, PUT)
  - frequency (raw count)
  - session_state (valid/invalid/expired)

Enhanced Features to Consider:
  
  1. Time-based:
     - Hour of day (0-23) - attacks often at night
     - Day of week (0-6) - weekend vs weekday patterns
     - Days since last login - inactive accounts risky
     
  2. Frequency-derived:
     - frequency_per_minute (not just total)
     - frequency_change (abnormal spike?)
     - requests_in_last_hour (fresh activity)
     
  3. Geographic (if available):
     - IP_country - unusual location access?
     - IP_is_vpn - suspicious privacy tool?
     
  4. Behavioral:
     - endpoint_diversity - doing different things?
     - method_diversity - mixing reads/writes?
     - session_age (how old is login?)
     
  5. Device-based:
     - user_agent_matches_normal (same device?)
     - is_mobile_vs_desktop (change in device type?)
```

**Implementation example:**

Edit [ai_access_control/load_dataset.py](ai_access_control/load_dataset.py) to add:
```python
# Instead of raw frequency, calculate rate
df['frequency_per_min'] = df['frequency'] / 5  # requests per 5 seconds

# Add time patterns (if you have timestamps)
df['hour'] = df['timestamp'].dt.hour
df['day_of_week'] = df['timestamp'].dt.dayofweek

# Calculate deviation from normal
user_avg_freq = df.groupby('role')['frequency'].mean()
df['frequency_deviation'] = (df['frequency'] - user_avg_freq) / user_avg_freq
```

**Expected improvement:**
- Current 5 features: ~85% accuracy
- Add 7-10 engineered features: ~90-92% accuracy
- Diminishing returns after 15+ features

---

### Strategy 4: Tune Model Hyperparameters

**Current settings in [ai_access_control/ml_pipeline.py](ai_access_control/ml_pipeline.py):**

```python
clf = DecisionTreeClassifier(
    max_depth=10,           # Tree depth
    min_samples_split=5,    # Minimum samples to split node
    min_samples_leaf=2,     # Minimum samples per leaf
    random_state=42
)
```

**Tuning guide:**

```
max_depth:
  Current: 10 (balanced)
  Lower (5-7): Simpler model, less overfitting, lower accuracy
  Higher (15+): Complex model, risks overfitting
  
  Strategy: Start at 5, increase by 2 each retraining
  Goal: Find sweet spot where test accuracy peaks
  
  👉 Best for YOUR case (50-200 samples): max_depth=7-8

min_samples_split:
  Current: 5 (reasonable)
  Lower (2-3): Splits more easily, high overfitting risk
  Higher (10+): Harder to split, underfitting risk
  
  👉 Best for YOUR case: min_samples_split=2-3

min_samples_leaf:
  Current: 2 (fine)
  Lower (1): Allows single sample leaves (high variance)
  Higher (5+): Groups samples together (bias)
  
  👉 Best for YOUR case: min_samples_leaf=1-2
```

**Quick optimization (change in code):**

In [ai_access_control/ml_pipeline.py](ai_access_control/ml_pipeline.py), find this line:
```python
clf = DecisionTreeClassifier(max_depth=10, ...)
```

Change to:
```python
clf = DecisionTreeClassifier(
    max_depth=7,              # ← Changed from 10
    min_samples_split=3,      # ← Changed from 5
    min_samples_leaf=1,       # ← Changed from 2
    random_state=42
)
```

Then retrain model → Compare accuracy before/after

**Expected improvement:**
- With optimal hyperparameters: +2-5% accuracy
- Added benefit: Better generalization (less overfitting)

---

### Strategy 5: Cross-Validation Analysis

**What is it?**
```
Problem: Your model might be lucky on THIS test split
         but fail on different data

Solution: k-Fold Cross-Validation
  - Split data into k=5 groups
  - Train on 4 groups, test on 1 group
  - Repeat 5 times
  - Average the accuracy
  
Result: More reliable accuracy estimate
```

**Implementation:**

Create a file [validation_check.py](validation_check.py):
```python
import pandas as pd
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier
from ai_access_control.load_dataset import load_from_db

# Load your data
df = load_from_db()  # Your training data
X = df[['role', 'endpoint', 'method', 'frequency', 'session_state']]
y = df['label']

# Encode categorical variables
X_encoded = pd.get_dummies(X, drop_first=True)

# 5-fold cross-validation
clf = DecisionTreeClassifier(max_depth=7)
scores = cross_val_score(clf, X_encoded, y, cv=5, scoring='accuracy')

print(f"Individual fold scores: {scores}")
print(f"Mean accuracy: {scores.mean():.2%}")
print(f"Std deviation: {scores.std():.2%}")

# If std is high (>5%), your model is unstable
# → Need more data or better features
```

**Interpretation:**
```
Scenario 1: Cross-val accuracy = 87 ± 1%
  ✅ Stable, trustworthy estimate
  
Scenario 2: Cross-val accuracy = 87 ± 8%
  ⚠️ Unstable, high variance
  → Probably need more training data
```

**Run after every retraining:**
```bash
python validation_check.py
```

---

### Strategy 6: Error Analysis - Find Weak Spots

**Identify what the model gets wrong:**

1. **Check confusion matrix:**
   ```
   Your model says ALLOW, but actually DENY → False Positive
   Your model says DENY, but actually ALLOW → False Negative
   ```

2. **Collect more data for failing patterns:**
   ```
   Example: Model always fails on "user + /admin/config" combination
   → Collect 20 more examples of exactly this pattern
   → Retrain
   → Test again
   ```

3. **Document patterns:**
   ```
   Failure Analysis:
   
   Type 1: False Positives (wrongly allowed)
     - Pattern: frequency > 80 with valid session
     - Frequency: 3 fails out of 150 tests
     - Action: Add more high-frequency DENY examples
     
   Type 2: False Negatives (wrongly denied)
     - Pattern: user role on /api/profile endpoint
     - Frequency: 2 fails out of 150 tests
     - Action: Add more legitimate /api/profile examples
   ```

4. **Targeted data collection:**
   - The 5 patterns where model fails most
   - Collect 10-20 additional examples per pattern
   - Retrain → accuracy improves 2-3%

---

### Summary: Quick Wins for Accuracy

| Strategy | Effort | Expected Gain | Best For |
|----------|--------|---------------|----------|
| Add more data (100+ samples) | ⭐⭐ Medium | +5-10% | Best ROI |
| Balance ALLOW/DENY ratio | ⭐ Easy | +3-8% | If imbalanced |
| Tune max_depth (5-8) | ⭐ Easy | +2-3% | Fine-tuning |
| Engineer new features | ⭐⭐⭐ Hard | +5-8% | Marginal gains |
| Cross-validation analysis | ⭐⭐ Medium | Diagnose issues | Debugging |
| Error analysis | ⭐⭐ Medium | +2-4% | Targeted fix |

**Priority order for YOUR system:**
1. **First**: Get 200+ samples (BIGGEST impact)
2. **Second**: Ensure 50/50 balance
3. **Third**: Tune hyperparameters
4. **Fourth**: Engineer features
5. **Fifth**: Deep error analysis

**Realistic target:**
- Start: 75-80% accuracy (50 samples, minimal data)
- Mid: 85-88% accuracy (200 samples, balanced)
- Target: 90%+ accuracy (500+ samples, engineered features)

---

## API Endpoints Reference

### POST /api/predict
**Check access for a request**

```bash
curl -X POST http://localhost:8000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "role": "user",
    "endpoint": "/api/data",
    "method": "GET",
    "frequency": 15,
    "session_state": "valid"
  }'
```

### POST /api/data
**Save a sample**

```bash
curl -X POST http://localhost:8000/api/data \
  -H "Content-Type: application/json" \
  -d '{
    "role": "user",
    "endpoint": "/api/data",
    "method": "GET",
    "frequency": 15,
    "session_state": "valid",
    "true_label": "allow"
  }'
```

### POST /api/train
**Train a new model**

```bash
curl -X POST http://localhost:8000/api/train
```

### POST /api/import/csv
**Import CSV data**

```bash
curl -X POST http://localhost:8000/api/import/csv \
  -F "file=@dataset.csv" \
  -F "limit=1000"
```

### GET /api/model/status
**Get model status**

```bash
curl http://localhost:8000/api/model/status
```

### GET /api/data
**Get recent samples**

```bash
curl http://localhost:8000/api/data?limit=10
```

---

## UI Features Explained

### Decision Badges

| Badge | Meaning | Color |
|-------|---------|-------|
| 🟢 **ALLOW** | Access granted | Green |
| 🔴 **DENY** | Access denied | Red |
| ⚪ R/A | Rule/AI indicator | Gray |

### Result Sections

**Rule-based Decision**
- Shows decision from hardcoded rules
- Fast, deterministic
- No confidence score

**AI Decision**
- Shows ML model prediction
- Includes confidence (0.0-1.0)
- More nuanced than rules

**Top Influencing Features**
- Which features affected the decision
- Importance percentage
- Helps understand model logic

### Tabs

| Tab | Purpose |
|-----|---------|
| Model Status | View current model details |
| Training | Train new models |
| Import Data | Upload CSV files |
| Recent Data | Browse database samples |

---

## Troubleshooting

### "No model available"
- Solution: You need labeled data first
- Steps: 
  1. Import CSV with labels OR
  2. Manually save 10+ samples with true_label
  3. Go to Training tab and click Train

### CSV Import Fails
- Check column names match exactly
- Ensure `role`, `endpoint`, `method`, `frequency`, `session_state` exist
- Convert `frequency` to numbers (not text)
- Check file encoding is UTF-8

### Predictions Not Working
- Make sure backend is running
- Check browser console (F12) for errors
- Verify all form fields are filled

### Model Training Takes Long
- Normal for large datasets (1000+ samples)
- Decision Tree auto-stops at max_depth=10
- Training uses all CPU cores efficiently

---

## Performance Tips

### Speed Up Training
```python
# In ml_pipeline.py, reduce tree depth:
TREE_MAX_DEPTH = 5  # instead of 10
```

### Speed Up Imports
```bash
# Import only first 1000 rows
python load_dataset.py "dataset.csv" 1000
```

### Better Predictions
- Train with at least 100 labeled samples
- Use balanced labels (roughly 50/50 allow/deny)
- Regularly retrain as new data arrives

---

## File Structure

```
ai_access_control/
├── main.py                    # FastAPI routes
├── models.py                  # Database models
├── db.py                      # Database setup
├── rule_engine.py             # Rule logic
├── ml_pipeline.py             # ML training/prediction
├── load_dataset.py            # CSV loader (NEW!)
├── requirements.txt           # Dependencies
├── static/
│   └── index.html            # New improved UI
└── tests/
    ├── test_api.py
    └── test_ml_pipeline.py
```

---

## Next Steps

1. ✅ Start server
2. ✅ Open http://localhost:8000
3. ✅ Import your dataset (recommended: start with 100-1000 samples)
4. ✅ Train a model
5. ✅ Test predictions
6. ✅ Compare rule-based vs AI decisions
7. ✅ Analyze feature importance

---

## Questions?

Check these files:
- Architecture: `System_Architecture_AI_Access_Control.md`
- Details: `IMPROVED_README.md`
- Code: `ai_access_control/` directory

---

**Ready to go!** 🎉

The system is now ready with a beautiful new UI and dataset import capabilities. Start making access control decisions with both rules and AI!
