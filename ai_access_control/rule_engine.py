from typing import Dict

# Rule engine for baseline access control decisions

def _analyze_input_values(sample: Dict) -> str:
    """
    Analyze input values to create context-aware explanation.
    Returns detailed analysis string.
    """
    role = sample.get("role", "").lower()
    endpoint = sample.get("endpoint", "").lower()
    method = sample.get("method", "").upper()
    frequency = float(sample.get("frequency", 0))
    session_state = sample.get("session_state", "").lower()
    
    analysis = []
    
    # Analyze frequency
    if frequency > 200:
        analysis.append(f"⚠️ Frequency {int(frequency)} rất cao (bình thường: 5-50)")
        analysis.append("→ Dấu hiệu bot, DDoS attack hoặc spamming")
    elif frequency > 100:
        analysis.append(f"⚠️ Frequency {int(frequency)} cao (bình thường: 5-50)")
        analysis.append("→ Có khả năng hoạt động bất thường")
    elif frequency > 50:
        analysis.append(f"⚠️ Frequency {int(frequency)} trung bình (bình thường: 5-50)")
        analysis.append("→ Hoạt động tích cực hơn bình thường")
    else:
        analysis.append(f"✓ Frequency {int(frequency)} bình thường")
    
    # Analyze method risk
    if method in ["DELETE", "PUT"]:
        analysis.append(f"⚠️ Method {method} là write operation (rủi ro cao)")
        analysis.append("→ Yêu cầu quyền cao hơn")
    elif method == "POST":
        analysis.append(f"⚠️ Method {method} là create operation (rủi ro trung bình)")
    else:
        analysis.append(f"✓ Method {method} là read-only operation (an toàn)")
    
    # Analyze session state
    if session_state == "valid":
        analysis.append("✓ Session hợp lệ (logged in)")
    elif session_state == "expired":
        analysis.append("❌ Session hết hạn (cần đăng nhập lại)")
    else:
        analysis.append(f"❌ Session không hợp lệ ({session_state})")
    
    # Analyze role
    analysis.append(f"👤 Role: {role} (quyền hạn: {_get_role_description(role)})")
    
    # Analyze endpoint
    analysis.append(f"🔗 Endpoint: {endpoint}")
    if endpoint.startswith("/admin"):
        analysis.append("→ Admin-only endpoint (yêu cầu quyền cao)")
    elif endpoint.startswith("/private"):
        analysis.append("→ Private endpoint (yêu cầu authentication)")
    elif endpoint == "/public":
        analysis.append("→ Public endpoint (có sẵn cho tất cả)")
    
    return "\n".join(analysis)

def _get_role_description(role: str) -> str:
    """Get human-readable description of role."""
    if role == "admin":
        return "Toàn quyền, truy cập mọi thứ"
    elif role == "user":
        return "Quyền hạn chế, không được truy cập admin"
    elif role == "guest":
        return "Quyền tối thiểu, không được truy cập bất kỳ API nào"
    return "Unknown"

def rule_decision(sample: Dict) -> Dict:
    """
    Evaluate access control based on predefined rules.
    Returns dict with decision (allow/deny) and detailed explanation.
    """
    role = sample.get("role", "").lower()
    endpoint = sample.get("endpoint", "").lower()
    method = sample.get("method", "").upper()
    frequency = float(sample.get("frequency", 0))
    session_state = sample.get("session_state", "").lower()
    
    # Build detailed analysis
    analysis = _analyze_input_values(sample)

    # Rule 1: Guest cannot access anything
    if role == "guest":
        return {
            "decision": "deny",
            "reason": (
                f"DENY - Guest users không có quyền truy cập bất kỳ endpoint nào.\n\n"
                f"📊 Chi tiết phân tích:\n{analysis}\n\n"
                f"💡 Giải pháp: Hãy đăng nhập với user account để có quyền truy cập."
            )
        }
    
    # Rule 2: Admin can access everything
    if role == "admin":
        reason_parts = [
            "ALLOW - Admin có quyền truy cập toàn bộ hệ thống.\n"
        ]
        
        # Add warnings if frequency is suspiciously high
        if frequency > 200:
            reason_parts.append(
                f"⚠️ CẢNH BÁO: Frequency {int(frequency)} rất cao!\n"
                f"Admin account được allowed nhưng hoạt động này bất thường.\n"
                f"→ Kiểm tra nếu account bị compromise."
            )
        
        reason_parts.append(f"\n📊 Chi tiết phân tích:\n{analysis}")
        
        return {
            "decision": "allow",
            "reason": "".join(reason_parts)
        }
    
    # Rule 3: Regular user rules
    if role == "user":
        # Check if frequency indicates attack
        if frequency > 150:
            return {
                "decision": "deny",
                "reason": (
                    f"DENY - Frequency {int(frequency)} rất cao, cho thấy dấu hiệu bot/DDoS.\n\n"
                    f"🚨 Phân tích chi tiết:\n{analysis}\n\n"
                    f"⚠️ Lý do DENY:\n"
                    f"1. Frequency vượt quá 150 (bình thường: 5-50)\n"
                    f"2. User role kết hợp với frequency cao = suspicious\n"
                    f"3. Policy từ chối requests có dấu hiệu attack\n\n"
                    f"💡 Giải pháp: Kiểm tra hoạt động account, report nếu là attack."
                )
            }
        
        # User cannot access /admin or any /admin/* paths
        if endpoint == "/admin" or endpoint.startswith("/admin/"):
            return {
                "decision": "deny",
                "reason": (
                    f"DENY - User không có quyền truy cập admin endpoints.\n\n"
                    f"🚫 Chi tiết vấn đề:\n{analysis}\n\n"
                    f"⚠️ Lý do DENY:\n"
                    f"1. Endpoint {endpoint} là admin-only\n"
                    f"2. User role không có quyền cao đủ để access\n"
                    f"3. Chỉ Admin mới có quyền truy cập loại endpoint này\n\n"
                    f"💡 Giải pháp: Thay đổi endpoint hoặc yêu cầu nâng cấp quyền."
                )
            }
        
        # User must have valid session for most operations
        if session_state != "valid":
            return {
                "decision": "deny",
                "reason": (
                    f"DENY - Session không hợp lệ, không được phép truy cập.\n\n"
                    f"🔐 Chi tiết phân tích:\n{analysis}\n\n"
                    f"⚠️ Lý do DENY:\n"
                    f"1. Session state = {session_state} (không hợp lệ)\n"
                    f"2. User phải có valid session để truy cập API\n"
                    f"3. Session hết hạn hoặc bị xóa\n\n"
                    f"💡 Giải pháp: Đăng nhập lại hoặc tạo session mới."
                )
            }
        
        # If frequency is moderately high, warn but allow
        reason_parts = ["ALLOW - User có session hợp lệ và endpoint được phép.\n"]
        if frequency > 50:
            reason_parts.append(
                f"\n⚠️ CẢNH BÁO: Frequency {int(frequency)} cao hơn bình thường.\n"
                f"Request được phép nhưng activity này bất thường. Giám sát lại nếu cần.\n"
            )
        reason_parts.append(f"\n📊 Chi tiết phân tích:\n{analysis}")
        
        return {
            "decision": "allow",
            "reason": "".join(reason_parts)
        }
    
    # Rule 4: Deny DELETE unless admin (already checked above)
    if method == "DELETE" and role != "admin":
        return {
            "decision": "deny",
            "reason": f"DENY - Chỉ Admin mới có quyền thực hiện DELETE operations. Role '{role}' không được phép xóa dữ liệu."
        }

    # Rule 5: Deny if frequency is very high (suspicious)
    if frequency > 100:
        return {
            "decision": "deny",
            "reason": f"DENY - Tần suất truy cập quá cao ({frequency} requests). Điều này có thể là dấu hiệu của hoạt động bất thường hoặc tấn công."
        }

    # Default: allow
    return {
        "decision": "allow",
        "reason": "ALLOW - Request tuân thủ tất cả các rule cơ bản."
    }
