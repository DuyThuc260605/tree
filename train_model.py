#!/usr/bin/env python
"""Train the ML model with improved hyperparameters"""

from ai_access_control.db import get_session
from ai_access_control.models import RequestSample, ModelRegistry
from ai_access_control import ml_pipeline
from sqlmodel import select
import pandas as pd
import json

# Load labeled data
with get_session() as session:
    rows = session.exec(select(RequestSample).where(RequestSample.true_label != None)).all()
    df = pd.DataFrame([{
        'role': r.role,
        'endpoint': r.endpoint,
        'method': r.method,
        'frequency': r.frequency,
        'session_state': r.session_state,
        'true_label': r.true_label
    } for r in rows])
    
    print(f'📚 Training with {len(df)} labeled samples...')
    result = ml_pipeline.train_from_dataframe(df)
    
    print(f'✅ Training completed!')
    print(f'Metrics:')
    print(f'  Accuracy:  {result["metrics"]["accuracy"]*100:.2f}%')
    print(f'  Precision: {result["metrics"]["precision"]*100:.2f}%')
    print(f'  Recall:    {result["metrics"]["recall"]*100:.2f}%')
    
    # Save to registry
    latest = session.exec(select(ModelRegistry).order_by(ModelRegistry.id.desc())).first()
    version = 'v1'
    if latest and latest.version.startswith('v'):
        try:
            n = int(latest.version.lstrip('v'))
            version = f'v{n+1}'
        except: 
            pass
    
    mr = ModelRegistry(
        version=version,
        metrics_json=json.dumps(result['metrics']),
        model_path=result['model_path']
    )
    session.add(mr)
    session.commit()
    print(f'📦 Model saved as {version}')
