# 🎯 Quick Reference Card

## 🚀 Start Server (One Command)
```bash
python -m uvicorn ai_access_control.main:app --reload --host 0.0.0.0 --port 8000
```

## 🌐 Open System
```
🔗 http://localhost:8000
```

---

## 🎯 Understanding Allow/Deny Decisions

### ALLOW (Green ✅)
- Permission **granted** for this request
- Request is **safe, legitimate, authorized**
- System: "You can access this"

### DENY (Red ❌)
- Permission **denied** for this request  
- Request is **risky, unauthorized, suspicious**
- System: "You cannot access this"

### How to Read Explanations

**Rule-Based Response:**
```
Decision: ALLOW ✅
Reason: DENY - Guest users cannot access. Only admins allowed.
         (This explains WHY the decision was made)
```

**AI-Based Response:**
```
Decision: ALLOW ✅ (87.3% Confidence)
Reason: ALLOW - Request appears legitimate based on...
Top Features:
  • session_state_valid: 78.3% (most important)
  • method_GET: 9.5%
  • role_user: 12.2%
```

**What it means:**
- ✅ or ❌: The actual ALLOW/DENY decision
- Confidence 87.3%: AI is 87.3% sure about this
- Features: Shows what influenced the decision
- Reason: Explains the logic in plain text

---

## 📥 Import Dataset

### Option A: Via UI (Easiest)
1. Go to "Model Management" → "Import Data" tab
2. Select your CSV file
3. Click "📥 Import"

### Option B: Via Command Line
```bash
python ai_access_control/load_dataset.py "path/to/dataset.csv"
```

### Option C: With Row Limit
```bash
python ai_access_control/load_dataset.py "path/to/dataset.csv" 1000
```

---

## 🎓 How to Use

### 1️⃣ **Input a Request**
- Select: Role, Endpoint, Method, Frequency, Session State
- Click: "🔍 Check Access"

### 2️⃣ **See Results**
- View: Rule-based decision
- View: AI decision + confidence
- View: Top influencing features

### 3️⃣ **Save for Training**
- Fill form + select "True Label"
- Click: "💾 Save Sample"

### 4️⃣ **Train Model**
- Go to: "Model Management" → "Training"
- Click: "🚀 Train New Model"

### 5️⃣ **View Model Metrics**
- Go to: "Model Management" → "Model Status"
- See: Accuracy, Precision, Recall

---

## 📋 CSV Format

```csv
created_at,role,endpoint,method,frequency,session_state,label
2025-12-08 07:40:43,guest,/admin,POST,25,expired,deny
2025-08-28 07:40:43,user,/api/data,GET,15,valid,allow
```

**Required columns:** `role, endpoint, method, frequency, session_state`  
**Optional columns:** `created_at, label`

---

## 🎨 UI Layout

```
┌─────────────────────────────────────────────────────────┐
│  🔐 AI ACCESS CONTROL SYSTEM - Research Platform       │
└─────────────────────────────────────────────────────────┘

┌──────────────────────────┬────────────────────────────┐
│  📋 Check Access Request │  📊 Decision Results       │
│                          │                            │
│  Role:      [dropdown]   │  Rule Decision: [badge]    │
│  Endpoint:  [dropdown]   │  AI Decision:   [badge]    │
│  Method:    [dropdown]   │                            │
│  Frequency: [input]      │  Top Features:             │
│  Session:   [dropdown]   │  • feature_1 (45%)         │
│                          │  • feature_2 (30%)         │
│  [Button] [Button]       │                            │
└──────────────────────────┴────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│  🤖 Model Management                                    │
│  [Status] [Training] [Import Data] [Recent Data]       │
│                                                         │
│  Model Status: ✓ Ready (v1)                            │
│  Accuracy: 89%  Precision: 91%  Recall: 85%            │
└─────────────────────────────────────────────────────────┘
```

---

## 🔴 Decision Badges

| Badge | Meaning |
|-------|---------|
| 🟢 **ALLOW** | Access granted |
| 🔴 **DENY** | Access denied |
| confidence: 0.95 | Model confidence |

---

## 📊 Model Metrics

| Metric | Meaning | Target |
|--------|---------|--------|
| **Accuracy** | Correct predictions overall | > 85% |
| **Precision** | Correct "allow" predictions | > 90% |
| **Recall** | All actual "allow" caught | > 80% |
| **F1-Score** | Balance of precision & recall | > 0.85 |

---

## ⚡ Performance Tips

✅ **Faster Training:**
- Start with 100-500 samples
- Use balanced data (50% allow, 50% deny)

✅ **Better Predictions:**
- Train with 1000+ labeled samples
- Retrain weekly with new data

✅ **Faster Imports:**
- Use `limit` parameter for large files
- Import in batches if > 10,000 rows

---

## 🆘 Troubleshooting

### Problem: "No model available"
**Solution:** Import data first, then train a model

### Problem: "CSV import fails"
**Check:**
- Column names are exact (role, endpoint, method, etc)
- File is UTF-8 encoded
- Numbers in frequency column (not text)

### Problem: "Slow training"
**Normal** for Decision Trees with 5000+ samples  
**Tip:** Increase `max_depth` in code for faster training

---

## 🔗 Useful Files

| File | Purpose |
|------|---------|
| `SETUP_GUIDE.md` | Detailed setup instructions |
| `IMPROVED_README.md` | Full documentation |
| `CHANGES.md` | What's new in this version |
| `load_dataset.py` | CSV loader script |
| `main.py` | API endpoints |

---

## 💻 API Examples

### Make a Prediction
```bash
curl -X POST http://localhost:8000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"role":"user","endpoint":"/api/data","method":"GET","frequency":15,"session_state":"valid"}'
```

### Train Model
```bash
curl -X POST http://localhost:8000/api/train
```

### Get Model Status
```bash
curl http://localhost:8000/api/model/status
```

### Import CSV
```bash
curl -X POST http://localhost:8000/api/import/csv \
  -F "file=@dataset.csv" \
  -F "limit=1000"
```

---

## 🎯 Example Workflow

```
1. python -m uvicorn ai_access_control.main:app --reload
2. Open http://localhost:8000
3. Go to "Import Data" tab → Upload CSV
4. Wait for "Import Successful" message
5. Go to "Training" tab → Click "Train Model"
6. Wait for training to complete
7. Go to "Model Status" to see metrics
8. Fill form and click "Check Access" to test
```

---

## 📱 Mobile Friendly?

✅ **Yes!** The UI is fully responsive:
- Works on phones (portrait & landscape)
- Works on tablets
- Works on desktops
- Touch-friendly buttons

---

## 🔒 Security Notes

⚠️ **For Development Only:**
- No authentication
- No rate limiting
- No HTTPS

✅ **For Production, Add:**
- User authentication (JWT)
- API rate limiting
- HTTPS/SSL
- Input validation
- Audit logging

---

## 📞 Need Help?

**Check these in order:**
1. `SETUP_GUIDE.md` - Quick start & troubleshooting
2. `IMPROVED_README.md` - Comprehensive reference
3. Browser console (F12) - JavaScript errors
4. Terminal output - Server logs

---

## 🎉 You're Ready!

The system is fully set up with:
- ✅ Modern responsive UI
- ✅ Dataset import capability
- ✅ Rule-based + AI decisions
- ✅ Model training framework
- ✅ Complete documentation

**Now go make some access control decisions!** 🚀

---

**Version:** 1.1  
**Last Updated:** February 25, 2026  
**Status:** Ready for use ✓
