# KIẾN TRÚC HỆ THỐNG NGHIÊN CỨU KIỂM SOÁT TRUY CẬP BẰNG AI

## 1. Tổng quan kiến trúc hệ thống

Kiến trúc hệ thống được đề xuất nhằm đánh giá và so sánh hai cách tiếp cận kiểm soát truy cập:
- Kiểm soát truy cập truyền thống dựa trên rule (rule-based)
- Kiểm soát truy cập dựa trên AI sử dụng mô hình Decision Tree

Hệ thống tập trung vào kiểm soát truy cập theo từng request và chỉ phục vụ mục đích nghiên cứu và đánh giá.

---

## 2. Các thành phần chính của hệ thống

### 2.1 Frontend
- HTML, CSS, JavaScript
- Giao diện nhập thông tin request
- Hiển thị kết quả allow/deny
- Xem báo cáo so sánh AI và rule-based

**Chức năng chính**
- Trang nhập request (role, endpoint, method, frequency, session state)
- Nút Check Access (gọi API predict)
- Nút Save Request (lưu dữ liệu)
- Trang quản trị: xem dữ liệu, train lại model, xem metrics

---

### 2.2 Backend (FastAPI / Flask)

**API Data**
- POST /api/data: Lưu request và nhãn
- GET /api/data: Lấy danh sách request

**API Model**
- POST /api/train: Huấn luyện mô hình Decision Tree
- GET /api/model/status: Trạng thái model và metrics

**API Predict**
- POST /api/predict: Phân loại request (allow/deny) và giải thích quyết định

---

### 2.3 AI Pipeline (Decision Tree)

**Preprocessing**
- Validate dữ liệu request
- Encode thuộc tính dạng categorical (OneHotEncoder)

**Training**
- Load dữ liệu từ DB hoặc CSV
- Train Decision Tree Classifier
- Đánh giá accuracy, precision, recall, confusion matrix
- Lưu model và metadata

**Inference & Explainability**
- Predict allow/deny
- Trích xuất decision path
- Xác định thuộc tính ảnh hưởng chính

---

### 2.4 Rule-based Module

- Áp dụng các rule cố định
- Trả quyết định allow/deny
- Làm baseline so sánh với AI

---

### 2.5 Database Schema (tối thiểu)

**Table: request_samples**
- id
- created_at
- role
- endpoint
- method
- frequency
- session_state
- true_label
- rule_decision
- ai_decision
- ai_probability

**Table: model_registry**
- id
- version
- trained_at
- metrics_json
- model_path

---

## 3. Luồng xử lý chính

### 3.1 Thu thập request
User nhập request → POST /api/data → Lưu DB

### 3.2 Dự đoán theo request
User nhập request → POST /api/predict  
Backend xử lý rule-based và AI → Trả kết quả

### 3.3 Train lại mô hình
Admin bấm Train → POST /api/train  
Huấn luyện Decision Tree → Lưu model mới

---

## 4. Ghi chú

- Hệ thống phục vụ nghiên cứu học thuật
- Không triển khai thực tế
- Decision Tree được chọn vì khả năng giải thích tốt
- Rule-based dùng làm mốc so sánh
