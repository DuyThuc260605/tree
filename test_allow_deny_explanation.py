"""
Test script to demonstrate Allow/Deny explanation in the AI Access Control system
"""

from ai_access_control.rule_engine import rule_decision
from ai_access_control.ml_pipeline import predict

# Test cases for Rule-Based Decision with Explanation
print("=" * 80)
print("RULE-BASED DECISION TESTS")
print("=" * 80)

test_cases = [
    {
        "name": "Guest trying to access API",
        "data": {"role": "guest", "endpoint": "/api/data", "method": "GET", "frequency": 5, "session_state": "valid"}
    },
    {
        "name": "Admin accessing DELETE endpoint",
        "data": {"role": "admin", "endpoint": "/admin/config", "method": "DELETE", "frequency": 2, "session_state": "valid"}
    },
    {
        "name": "User with invalid session",
        "data": {"role": "user", "endpoint": "/api/users", "method": "GET", "frequency": 10, "session_state": "invalid"}
    },
    {
        "name": "User accessing admin endpoint",
        "data": {"role": "user", "endpoint": "/admin/settings", "method": "GET", "frequency": 5, "session_state": "valid"}
    },
    {
        "name": "User with suspicious frequency",
        "data": {"role": "user", "endpoint": "/api/data", "method": "GET", "frequency": 150, "session_state": "valid"}
    },
    {
        "name": "User with valid session accessing normal endpoint",
        "data": {"role": "user", "endpoint": "/api/profile", "method": "GET", "frequency": 3, "session_state": "valid"}
    }
]

for test_case in test_cases:
    print(f"\n📝 Test: {test_case['name']}")
    print(f"   Input: {test_case['data']}")
    result = rule_decision(test_case['data'])
    print(f"   Decision: {result['decision'].upper()}")
    print(f"   Reason: {result['reason']}")
    print("-" * 80)

# Test AI prediction with explanation
print("\n" + "=" * 80)
print("AI-BASED DECISION TESTS (requires trained model)")
print("=" * 80)

ai_test_cases = [
    {
        "name": "Normal user request",
        "data": {"role": "user", "endpoint": "/api/data", "method": "GET", "frequency": 5, "session_state": "valid"}
    },
    {
        "name": "Suspicious frequency",
        "data": {"role": "user", "endpoint": "/api/data", "method": "POST", "frequency": 80, "session_state": "valid"}
    }
]

for test_case in ai_test_cases:
    print(f"\n🤖 Test: {test_case['name']}")
    print(f"   Input: {test_case['data']}")
    result = predict(test_case['data'])
    print(f"   Decision: {result['ai_decision'].upper()}")
    print(f"   Confidence: {result['ai_probability']*100:.1f}%")
    print(f"   Reason: {result['explanation'].get('reason', 'N/A')}")
    if result['explanation'].get('top_features'):
        print(f"   Top Features:")
        for feat in result['explanation']['top_features'][:3]:
            print(f"     - {feat['feature']}: {feat['importance']*100:.1f}%")
    print("-" * 80)

print("\n" + "=" * 80)
print("✅ Test complete!")
print("=" * 80)
