#!/usr/bin/env python
"""Add test data to the database for testing"""

from ai_access_control.db import get_session
from ai_access_control.models import RequestSample
from ai_access_control.rule_engine import rule_decision
import random

# Test cases to add
TEST_CASES = [
    # (role, endpoint, method, frequency, session_state, true_label, description)
    
    # ===== GUEST Cases (all should DENY) =====
    ("guest", "/api/data", "GET", 5, "valid", "deny", "Guest trying to access API"),
    ("guest", "/admin", "GET", 5, "valid", "deny", "Guest trying to access admin"),
    ("guest", "/public", "GET", 5, "valid", "deny", "Guest on public endpoint"),
    
    # ===== USER Cases =====
    # User with valid session should ALLOW (except /admin)
    ("user", "/api/data", "GET", 5, "valid", "allow", "User accessing API with valid session"),
    ("user", "/api/users", "GET", 8, "valid", "allow", "User getting users info"),
    ("user", "/public", "GET", 3, "valid", "allow", "User on public endpoint"),
    ("user", "/user/profile", "GET", 2, "valid", "allow", "User accessing own profile"),
    
    # User with expired session should DENY
    ("user", "/api/data", "GET", 5, "expired", "deny", "User with expired session"),
    ("user", "/public", "POST", 5, "expired", "deny", "User expired session on POST"),
    
    # User trying to access /admin should DENY (even with valid session)
    ("user", "/admin", "GET", 5, "valid", "deny", "User trying to access admin"),
    ("user", "/admin", "POST", 5, "valid", "deny", "User trying to modify admin"),
    ("user", "/admin/users", "GET", 5, "valid", "deny", "User accessing admin subpath"),
    
    # ===== ADMIN Cases (all should ALLOW) =====
    ("admin", "/admin", "GET", 5, "valid", "allow", "Admin accessing admin panel"),
    ("admin", "/admin", "POST", 10, "valid", "allow", "Admin modifying admin"),
    ("admin", "/api/data", "DELETE", 50, "valid", "allow", "Admin deleting data"),
    ("admin", "/api/data", "GET", 15, "expired", "allow", "Admin even with expired session"),
    ("admin", "/public", "GET", 5, "valid", "allow", "Admin on public endpoint"),
]

def add_test_data():
    """Add test cases to database"""
    with get_session() as session:
        count = 0
        
        for role, endpoint, method, frequency, session_state, true_label, description in TEST_CASES:
            # Calculate rule-based decision for this sample
            sample_dict = {
                "role": role,
                "endpoint": endpoint,
                "method": method,
                "frequency": frequency,
                "session_state": session_state
            }
            rule_dec = rule_decision(sample_dict)
            
            obj = RequestSample(
                role=role,
                endpoint=endpoint,
                method=method,
                frequency=frequency,
                session_state=session_state,
                true_label=true_label,
                rule_decision=rule_dec
            )
            
            session.add(obj)
            count += 1
            print(f"✓ Added: {description}")
            print(f"  Rule: {rule_dec} | True: {true_label} {'✓' if rule_dec == true_label else '⚠ DIFF'}")
        
        session.commit()
        print(f"\n✅ Added {count} test cases to database!")

if __name__ == "__main__":
    add_test_data()
