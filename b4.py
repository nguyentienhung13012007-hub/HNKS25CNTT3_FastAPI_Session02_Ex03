# input:id (mã số), name (tên sinh viên) và status (trạng thái học tập).
# output:message: Chuỗi thông báo trạng thái kết quả. data: Danh sách (Array) các đối tượng sinh viên thỏa mãn điều kiện lọc (hoặc mảng rỗng nếu không có dữ liệu).

# thuộc tính trạng thái của sinh viên phải bằng chuỗi chính xác là: status == "active"

# Bước 1: Khởi tạo ứng dụng FastAPI và thiết lập endpoint lắng nghe bằng decorator @app.get("/students/active").

# Bước 2: Tạo một danh sách rỗng (ví dụ: active_students = []) để chuẩn bị lưu trữ kết quả lọc.

# Bước 3: Sử dụng vòng lặp (vòng for hoặc list comprehension) duyệt qua từng phần tử sinh viên trong danh sách students gốc.

# Bước 4: Kiểm tra điều kiện: Nếu student["status"] == "active", thêm sinh viên đó vào danh sách active_students.

# Bước 5: Kiểm tra kết quả sau khi lọc:

# Nếu danh sách lọc được bị rỗng (len(active_students) == 0), trả về JSON có message: "Không có sinh viên đang học" và data: [].

# Nếu tìm thấy sinh viên, trả về JSON có message: "Danh sách sinh viên đang học" kèm data là danh sách đã lọc.
# code:
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_students = [student for student in students if student["status"] == "active"]
    
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }