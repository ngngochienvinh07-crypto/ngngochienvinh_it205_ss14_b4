# PHÂN TÍCH THIẾT KẾ HÀM

# Tên hàm: calculate_average(student)
# Input: student (dictionary sinh viên)
# Output: float (điểm trung bình)
# Pseudocode:
# - Lấy điểm Toán, Lý, Hóa
# - Tính trung bình
# - Trả về kết quả

# Tên hàm: display_grades(records)
# Input: records (danh sách sinh viên)
# Output: None
# Pseudocode:
# - Kiểm tra danh sách có rỗng không
# - Duyệt từng sinh viên
# - Gọi calculate_average()
# - Xếp loại học lực
# - In bảng điểm

# Tên hàm: update_student_score(records)
# Input: records (danh sách sinh viên)
# Output: None
# Pseudocode:
# - Nhập mã sinh viên
# - Tìm sinh viên theo mã
# - Nếu không tìm thấy thì báo lỗi
# - Chọn môn học cần sửa
# - Nhập điểm mới
# - Kiểm tra điểm hợp lệ
# - Cập nhật điểm

# Tên hàm: generate_report(records)
# Input: records (danh sách sinh viên)
# Output: None
# Pseudocode:
# - Kiểm tra danh sách rỗng
# - Duyệt danh sách sinh viên
# - Gọi calculate_average()
# - Đếm số lượng đỗ và trượt
# - Tính tỷ lệ %
# - In báo cáo

# Tên hàm: find_valedictorian(records)
# Input: records (danh sách sinh viên)
# Output: None
# Pseudocode:
# - Kiểm tra danh sách rỗng


student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]
def average(student):
    return (student['math']+student['physics']+student['chemistry'])/3

def get_rank(avg):
    if avg >=8:
        return "Giỏi"
    elif avg >=6.5:
        return "Khá"
    elif avg >=5:
        return "Trung bình"
    else:
        return "Yếu"
    
def display_grades(records):
    if not len(records):
        print("Danh sách rỗng")
    else:
        print("--- BẢNG ĐIỂM SINH VIÊN ---")
        for i,index in enumerate(records):
            avg = average(index)
            rank = get_rank(avg)
            print(f"{i+1}. [{index['student_id']}]{index['name']:<3} | Toán: {index['math']} | Lý: {index['physics']} | Hóa: {index['chemistry']} | ĐTB:{(avg)} | Xếp loại:{(rank)}")

def update_student_score(records):
    while True:
        student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
        if not student_id:
            print("Mã sinh viên không được để trống")
            continue
        break
    student_found = None
    for student in records:
        if student["student_id"] == student_id:
            student_found = student
            break
    if student_found is None:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return

    while True:
        subject = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
        if subject in ["1", "2", "3"]:
            break
        print("Môn học không hợp lệ")

    while True:
        try:
            new_score = float(input("Nhập điểm mới: "))
            if 0 <= new_score <= 10:
                break
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
    if subject == "1":
        student_found["math"] = new_score
        subject_name = "Toán"
    elif subject == "2":
        student_found["physics"] = new_score
        subject_name = "Lý"
    else:
        student_found["chemistry"] = new_score
        subject_name = "Hóa"
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{student_found['name']}' thành {new_score}.")

def generate_report(records):
    if len(records) == 0:
        print("Danh sách rỗng")
        return
    count_student_pass = 0
    count_student_fail = 0
    for student in records:
        avg = average(student)
        if avg >=5:
            count_student_pass += 1
        else:
            count_student_fail += 1
    total_student = len(records)
    pass_percent = count_student_pass/total_student*100
    fail_percent = count_student_fail/total_student*100
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_student}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {count_student_pass} sinh viên (Chiếm {pass_percent}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {count_student_fail} sinh viên (Chiếm {fail_percent}%)")

def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    max_avg = 0
    valedictorian = None

    for student in records:
        avg = average(student)
        if avg > max_avg:
            max_avg = avg
            valedictorian = student

    print("--- VINH DANH THỦ KHOA ---")
    print(f"Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f"Điểm Trung Bình: {max_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")
    
def main():
    while True:
        print("""=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê
4. Tìm sinh viên thủ khoa
5. Thoát
================================
Chọn chức năng (1-5):""")
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                display_grades(student_records)
            case "2":
                update_student_score(student_records)
            case "3":
                generate_report(student_records)
            case "4":
                find_valedictorian(student_records)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn ko hợp lệ")
main()