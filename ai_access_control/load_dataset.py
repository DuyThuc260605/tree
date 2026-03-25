"""
Script to load the request_access_dataset into the database
"""
import pandas as pd
import sys
from pathlib import Path
from datetime import datetime
from sqlmodel import Session
from ai_access_control.db import create_db_and_tables, engine
from ai_access_control.models import RequestSample
from ai_access_control.rule_engine import rule_decision


def load_dataset(csv_path: str, limit: int = None):
    """Load CSV dataset into database"""
    
    print(f"Loading dataset from: {csv_path}")
    
    # Read CSV
    df = pd.read_csv(csv_path)
    print(f"Total rows in CSV: {len(df)}")
    print(f"Columns found: {list(df.columns)}")
    
    # Check for frequency column (accept both 'frequency' and 'request_frequency')
    if 'request_frequency' in df.columns and 'frequency' not in df.columns:
        print("Renaming 'request_frequency' → 'frequency'")
        df = df.rename(columns={'request_frequency': 'frequency'})
    
    if limit:
        df = df.head(limit)
        print(f"Limiting to: {limit} rows")
    
    # Create tables
    create_db_and_tables()
    print("Database tables created/verified")
    
    # Process and insert
    with Session(engine) as session:
        for idx, row in df.iterrows():
            try:
                # Parse created_at
                created_at = pd.to_datetime(row['created_at'])
                
                # Get rule decision
                sample_dict = {
                    'role': row['role'],
                    'endpoint': row['endpoint'],
                    'method': row['method'],
                    'frequency': float(row['frequency']),
                    'session_state': row['session_state']
                }
                
                rule_dec = rule_decision(sample_dict)
                
                # Create sample object
                sample = RequestSample(
                    created_at=created_at,
                    role=row['role'],
                    endpoint=row['endpoint'],
                    method=row['method'],
                    frequency=float(row['frequency']),
                    session_state=row['session_state'],
                    true_label=row['label'],  # from CSV
                    rule_decision=rule_dec
                )
                
                session.add(sample)
                
                if (idx + 1) % 100 == 0:
                    print(f"Processed: {idx + 1} rows...")
                    
            except Exception as e:
                print(f"Error processing row {idx}: {e}")
                continue
        
        # Commit all
        session.commit()
        print(f"✓ Successfully loaded {len(df)} samples into database!")


if __name__ == "__main__":
    # Default path - adjust as needed
    csv_path = r"c:\Users\LENOVO\Downloads\request_access_dataset_10000_raw_text.csv"
    
    # Check if custom path provided
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
    
    # Check if limit provided
    limit = None
    if len(sys.argv) > 2:
        try:
            limit = int(sys.argv[2])
        except ValueError:
            print(f"Invalid limit value: {sys.argv[2]}")
    
    # Verify file exists
    if not Path(csv_path).exists():
        print(f"Error: File not found - {csv_path}")
        sys.exit(1)
    
    # Load data
    load_dataset(csv_path, limit)
