import pandas as pd
from ai_access_control import ml_pipeline


def test_train_and_predict_small():
    df = pd.DataFrame([
        {"role":"user","endpoint":"/items","method":"GET","session_state":"active","frequency":1,"true_label":"allow"},
        {"role":"user","endpoint":"/items","method":"DELETE","session_state":"active","frequency":1,"true_label":"deny"},
        {"role":"admin","endpoint":"/items","method":"DELETE","session_state":"active","frequency":1,"true_label":"allow"},
        {"role":"service","endpoint":"/internal","method":"POST","session_state":"system","frequency":10,"true_label":"allow"},
    ])
    res = ml_pipeline.train_from_dataframe(df)
    assert "metrics" in res

    sample = {"role":"user","endpoint":"/items","method":"GET","session_state":"active","frequency":1}
    pred = ml_pipeline.predict(sample)
    assert "ai_decision" in pred
