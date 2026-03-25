from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from sqlmodel import select
from ai_access_control.db import create_db_and_tables, get_session
from ai_access_control.models import RequestSample, ModelRegistry
from ai_access_control.rule_engine import rule_decision
from ai_access_control import ml_pipeline
import json
from pathlib import Path
from fastapi.responses import FileResponse
import pandas as pd
from datetime import datetime
import io

app = FastAPI(title="AI Access Control Research API")

# Setup static files
static_dir = Path(__file__).resolve().parent / "static"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

create_db_and_tables()

class SampleIn(BaseModel):
    role: str
    endpoint: str
    method: str
    frequency: float = 0
    session_state: str
    true_label: Optional[str] = None


@app.post("/api/data")
def post_data(sample: SampleIn):
    s = sample.dict()
    rule_result = rule_decision(s)
    obj = RequestSample(
        role=s["role"], endpoint=s["endpoint"], method=s["method"],
        frequency=s["frequency"], session_state=s["session_state"],
        true_label=s.get("true_label"),
        rule_decision=rule_result["decision"],
        rule_reason=rule_result["reason"]
    )
    with get_session() as session:
        session.add(obj)
        session.commit()
        session.refresh(obj)
    return {
        "id": obj.id,
        "rule_decision": rule_result["decision"],
        "rule_reason": rule_result["reason"]
    }



@app.get("/api/data")
def get_data(limit: int = 100):
    with get_session() as session:
        items = session.exec(select(RequestSample).order_by(RequestSample.created_at.desc()).limit(limit)).all()
        return items


@app.post("/api/predict")
def predict(sample: SampleIn):
    s = sample.dict()
    rule_result = rule_decision(s)
    ai_result = ml_pipeline.predict(s)

    # persist a sample entry (no true_label by default)
    obj = RequestSample(
        role=s["role"], endpoint=s["endpoint"], method=s["method"],
        frequency=s["frequency"], session_state=s["session_state"],
        rule_decision=rule_result["decision"],
        rule_reason=rule_result["reason"],
        ai_decision=ai_result.get("ai_decision"),
        ai_probability=ai_result.get("ai_probability"),
        ai_explanation=ai_result.get("explanation", {}).get("reason")
    )
    with get_session() as session:
        session.add(obj)
        session.commit()
        session.refresh(obj)

    return {
        "rule_based": {
            "decision": rule_result["decision"],
            "reason": rule_result["reason"]
        },
        "ai_based": {
            "decision": ai_result.get("ai_decision"),
            "confidence": ai_result.get("ai_probability"),
            "reason": ai_result.get("explanation", {}).get("reason"),
            "top_features": ai_result.get("explanation", {}).get("top_features", [])
        }
    }



@app.post("/api/train")
def train_model():
    # Load labeled data and train
    with get_session() as session:
        rows = session.exec(select(RequestSample).where(RequestSample.true_label != None)).all()
        import pandas as pd
        if not rows:
            raise HTTPException(status_code=400, detail="No labeled data available for training")
        df = pd.DataFrame([{
            "role": r.role, "endpoint": r.endpoint, "method": r.method,
            "frequency": r.frequency, "session_state": r.session_state,
            "true_label": r.true_label
        } for r in rows])
        result = ml_pipeline.train_from_dataframe(df)
        # compute next version automatically based on latest registry entry
        latest = session.exec(select(ModelRegistry).order_by(ModelRegistry.id.desc())).first()
        if latest and isinstance(latest.version, str) and latest.version.startswith("v"):
            try:
                n = int(latest.version.lstrip("v"))
                version = f"v{n+1}"
            except Exception:
                version = "v1"
        else:
            version = "v1"

        # save registry entry
        mr = ModelRegistry(version=version, metrics_json=json.dumps(result["metrics"]), model_path=result["model_path"])
        session.add(mr)
        session.commit()
        session.refresh(mr)
        
        return {
            "version": mr.version,
            "metrics": result["metrics"],
            "trained_at": mr.trained_at.isoformat()
        }

@app.get("/")
def serve_index():
    index_file = static_dir / "index.html"
    if index_file.exists():
        return FileResponse(index_file, media_type="text/html")
    return {"status": "index.html not found"}


@app.get("/api/model/status")
def model_status():
    with get_session() as session:
        m = session.exec(select(ModelRegistry).order_by(ModelRegistry.trained_at.desc())).first()
        if not m:
            return {"status": "no_model"}
        return {"status": "ready", "model": {"id": m.id, "version": m.version, "trained_at": m.trained_at, "metrics": json.loads(m.metrics_json)}}


@app.post("/api/import/csv")
async def import_csv(file: UploadFile = File(...), limit: Optional[int] = None):
    """
    Import CSV file with request data
    Expected columns: role, endpoint, method, frequency (or request_frequency), session_state, label
    """
    try:
        # Read uploaded file
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        
        # Check for frequency column (accept both 'frequency' and 'request_frequency')
        if 'request_frequency' in df.columns and 'frequency' not in df.columns:
            df = df.rename(columns={'request_frequency': 'frequency'})
        
        # Validate required columns
        required_cols = ['role', 'endpoint', 'method', 'frequency', 'session_state']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            raise HTTPException(status_code=400, detail=f"Missing columns: {missing_cols}. Your CSV has: {list(df.columns)}")
        
        # Limit if specified
        if limit:
            df = df.head(limit)
        
        # Insert into database
        imported_count = 0
        with get_session() as session:
            for idx, row in df.iterrows():
                try:
                    sample_dict = {
                        'role': str(row['role']).strip(),
                        'endpoint': str(row['endpoint']).strip(),
                        'method': str(row['method']).strip(),
                        'frequency': float(row['frequency']),
                        'session_state': str(row['session_state']).strip()
                    }
                    
                    rule_result = rule_decision(sample_dict)
                    
                    sample = RequestSample(
                        role=sample_dict['role'],
                        endpoint=sample_dict['endpoint'],
                        method=sample_dict['method'],
                        frequency=sample_dict['frequency'],
                        session_state=sample_dict['session_state'],
                        true_label=str(row.get('label', '')).strip() if pd.notna(row.get('label')) else None,
                        rule_decision=rule_result["decision"],
                        rule_reason=rule_result["reason"]
                    )
                    
                    session.add(sample)
                    imported_count += 1
                    
                except Exception as e:
                    # Skip problematic rows
                    continue
            
            session.commit()
        
        return {
            "status": "success",
            "imported_count": imported_count,
            "total_rows": len(df),
            "message": f"Imported {imported_count} samples from CSV"
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

