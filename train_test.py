import json
import urllib.request

# Save more training samples
samples = [
    {'role': 'admin', 'endpoint': '/admin/config', 'method': 'DELETE', 'frequency': 2, 'session_state': 'valid', 'true_label': 'allow'},
    {'role': 'guest', 'endpoint': '/api/data', 'method': 'GET', 'frequency': 1, 'session_state': 'invalid', 'true_label': 'deny'},
    {'role': 'user', 'endpoint': '/admin/users', 'method': 'POST', 'frequency': 5, 'session_state': 'valid', 'true_label': 'deny'},
    {'role': 'user', 'endpoint': '/api/profile', 'method': 'GET', 'frequency': 3, 'session_state': 'valid', 'true_label': 'allow'},
    {'role': 'user', 'endpoint': '/api/data', 'method': 'POST', 'frequency': 200, 'session_state': 'valid', 'true_label': 'deny'},
    {'role': 'admin', 'endpoint': '/admin/users', 'method': 'GET', 'frequency': 1, 'session_state': 'valid', 'true_label': 'allow'},
    {'role': 'guest', 'endpoint': '/admin', 'method': 'DELETE', 'frequency': 150, 'session_state': 'expired', 'true_label': 'deny'},
]

count = 0
for sample in samples:
    data = json.dumps(sample).encode('utf-8')
    req = urllib.request.Request(
        'http://localhost:8000/api/data',
        data=data,
        headers={'Content-Type': 'application/json'}
    )
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read())
            count += 1
    except Exception as e:
        print(f"Error: {e}")

print(f"Saved {count + 1} total samples (including first one)")

# Now train model
data = b"{}"
req = urllib.request.Request(
    'http://localhost:8000/api/train',
    data=data,
    headers={'Content-Type': 'application/json'}
)
with urllib.request.urlopen(req) as response:
    result = json.loads(response.read())
    print("\nModel trained successfully!")
    print(f"Version: {result.get('version')}")
    print(f"Accuracy: {result.get('metrics', {}).get('accuracy', 0):.2%}")
    print(f"Precision: {result.get('metrics', {}).get('precision', 0):.2%}")
    print(f"Recall: {result.get('metrics', {}).get('recall', 0):.2%}")

# Test AI prediction
print("\n" + "="*80)
print("Testing AI predictions with detailed explanations:")
print("="*80 + "\n")

test_cases = [
    {'role': 'user', 'endpoint': '/public', 'method': 'POST', 'frequency': 2000, 'session_state': 'valid'},
    {'role': 'user', 'endpoint': '/api/data', 'method': 'GET', 'frequency': 15, 'session_state': 'valid'},
    {'role': 'user', 'endpoint': '/api/data', 'method': 'POST', 'frequency': 150, 'session_state': 'valid'},
]

for i, test in enumerate(test_cases, 1):
    data = json.dumps(test).encode('utf-8')
    req = urllib.request.Request(
        'http://localhost:8000/api/predict',
        data=data,
        headers={'Content-Type': 'application/json'}
    )
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read())
    
    print(f"Test {i}: frequency={test['frequency']}, method={test['method']}, endpoint={test['endpoint']}")
    print(f"\nAI Decision: {result.get('ai_based', {}).get('decision', '?').upper()}")
    print(f"Confidence: {result.get('ai_based', {}).get('confidence', 0)*100:.1f}%")
    print(f"\nExplanation:\n{result.get('ai_based', {}).get('reason', 'N/A')}")
    print("\n" + "-"*80 + "\n")
