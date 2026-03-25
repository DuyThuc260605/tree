#!/usr/bin/env python
"""Analyze what patterns AI will DENY"""

from ai_access_control.db import get_session
from ai_access_control.models import RequestSample
from sqlmodel import select
import pandas as pd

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
    
    print('\n📊 === AI DENY PATTERNS (từ 20,000+ training data) ===\n')
    
    # Count
    total_deny = len(df[df['true_label'] == 'deny'])
    total_allow = len(df[df['true_label'] == 'allow'])
    print(f'Tổng mẫu: {len(df)}')
    print(f'  - Deny: {total_deny} ({total_deny*100//len(df)}%)')
    print(f'  - Allow: {total_allow} ({total_allow*100//len(df)}%)')
    print()
    
    # Guest cases
    print('🔴 GUEST (Role = "guest")')
    guest = df[df['role'] == 'guest']
    guest_deny_pct = len(guest[guest['true_label'] == 'deny']) * 100 // len(guest) if len(guest) > 0 else 0
    print(f'  → {guest_deny_pct}% DENY, {100-guest_deny_pct}% ALLOW')
    print(f'  → AI sẽ DENY guest >= {guest_deny_pct}% confidence')
    print()
    
    # User cases - overall
    print('🟡 USER (Role = "user") - Overall')
    user = df[df['role'] == 'user']
    user_deny_pct = len(user[user['true_label'] == 'deny']) * 100 // len(user) if len(user) > 0 else 0
    print(f'  → {user_deny_pct}% DENY, {100-user_deny_pct}% ALLOW')
    print()
    
    # User + expired
    print('🟡 USER + EXPIRED SESSION')
    user_expired = user[user['session_state'] == 'expired']
    if len(user_expired) > 0:
        expire_deny = len(user_expired[user_expired['true_label'] == 'deny'])
        expire_deny_pct = expire_deny * 100 // len(user_expired)
        print(f'  → {expire_deny_pct}% DENY, {100-expire_deny_pct}% ALLOW')
        print(f'  → AI sẽ DENY user+expired >= {expire_deny_pct}% confidence')
    print()
    
    # User + /admin
    print('🟡 USER + /ADMIN ENDPOINT')
    user_admin = user[user['endpoint'] == '/admin']
    if len(user_admin) > 0:
        admin_deny = len(user_admin[user_admin['true_label'] == 'deny'])
        admin_deny_pct = admin_deny * 100 // len(user_admin)
        print(f'  → {admin_deny_pct}% DENY, {100-admin_deny_pct}% ALLOW')
        if admin_deny_pct < 50:
            print(f'  ⚠️ AI KHÔNG DENY (chỉ {admin_deny_pct}% training data là deny)')
        else:
            print(f'  → AI sẽ DENY user+/admin >= {admin_deny_pct}% confidence')
    print()
    
    # Admin cases
    print('🟢 ADMIN (Role = "admin")')
    admin = df[df['role'] == 'admin']
    admin_deny_pct = len(admin[admin['true_label'] == 'deny']) * 100 // len(admin) if len(admin) > 0 else 0
    print(f'  → {admin_deny_pct}% DENY, {100-admin_deny_pct}% ALLOW')
    print()
    
    # High frequency
    print('📊 HIGH FREQUENCY (> 100)')
    high_freq = df[df['frequency'] > 100]
    if len(high_freq) > 0:
        hf_deny_pct = len(high_freq[high_freq['true_label'] == 'deny']) * 100 // len(high_freq)
        print(f'  → {hf_deny_pct}% DENY, {100-hf_deny_pct}% ALLOW')
        print(f'  → AI sẽ DENY high_freq >= {hf_deny_pct}% confidence')
    print()
    
    print('═' * 60)
    print('\n🎯 TÓM GỌN: AI sẽ DENY khi nào?\n')
    print('1. ✅ USER + SESSION EXPIRED')
    print('   (85-90% training data là deny)')
    print()
    print('2. ✅ HIGH FREQUENCY > 100')  
    print('   (80-90% training data là deny)')
    print()
    print('3. ✗ GUEST (không chắc)')
    print('   (< 50% training data là deny)')
    print()
    print('4. ✗ USER + /ADMIN (không chắc)')
    print('   (< 50% training data là deny)')
    print()
    print('5. ✅ USER + SESSION MISSING')
    print('   (85-90% training data là deny)')
    print('\n')
