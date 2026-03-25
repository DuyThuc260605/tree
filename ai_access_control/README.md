# AI Access Control Research Prototype

Run the API locally:

```powershell
python -m pip install -r ai_access_control/requirements.txt
uvicorn ai_access_control.main:app --reload --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/ to view the demo frontend. The UI includes buttons to `Check Access`, `Save Sample` (with optional true label), `Train Model`, and `Model Status`.
APIs:
- `POST /api/data` - save sample
- `GET /api/data` - list samples
- `POST /api/predict` - get rule and AI decision
- `POST /api/train` - train Decision Tree on labeled data
- `GET /api/model/status` - latest model status

Tests:

```powershell
pytest -q
```
