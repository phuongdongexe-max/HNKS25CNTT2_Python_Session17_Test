info_students = [{
    "id": "SV001",
    "full_name": "Nguyen Van A",
    "math_score": 8.5,
    "physic_score": 7.0,
    "scient_score": 9.0,
    "avg_score": 8.17,
    "rating": "Giỏi"
}]

# info_students = []

# Chức năng 1: Hiển thị danh sách sinh viên
def display_list():
    print("\n")
    print("-----DANH SÁCH SINH VIÊN-----")
    print("-----------------------------")
    if info_students == []:
        print("Danh sách trống!!!")
        print("\n")
    else:
        print("|   ID   |     Tên sinh viên     |  Điểm toán  |  Điểm lý   |   Điểm hóa   |   Điểm TB   |   Xếp loại  |" )
        for s in info_students:
            print(f"|{s["id"] :7} | {s["full_name"] :25} | {s["math_score"] :7} | {s["physic_score"] :7} | {s["scient_score"] :7} | {s["avg_score"] :7} | {s["rating"] :7}|")
            print("-" * 45)
            
# Chức năng 2: Tiếp nhận sinh viên
def add_student():
    while True:
        id = input("Nhập mã sinh viên: ").strip().upper()
        flag = False
        for i in info_students:
            if i["id"] == id:
                print("ID đã tồn tại!!!")
                flag = True
                break
        if not flag:
            full_name = input("Tên sinh viên là: ").title()
            math_score = float(input("Nhập điểm toán: "))
            physic_score = float(input("Nhập điểm lý: "))
            scient_score = float(input("Nhập điểm hóa: "))
            info_students.append({
                "id": id,
                "full_name": full_name,
                "math_score": math_score,
                "physic_score": physic_score,
                "scient_score": scient_score
            })
            print(f"Thêm sinh viên viên mới thành công có ID: {id} và Tên: {full_name}")
            print("\n")
            break
    

# Chức năng 3: Cập nhật kết quả học tập
def update_point():
    print("\n")
    print("-----CẬP NHẬT ĐIỂM SỐ SINH VIÊN------")
    id = input("Nhập ID của sinh viên cần cập nhật điểm số: ")
    for find_id in info_students:
        if id == find_id["id"]:
            print(f"Tên sinh viên: {find_id["full_name"]}")
            math_score = float(input(f"Nhập điểm toán mới cho sinh viên (Điểm cũ là: {find_id["math_score"]}): "))
            physic_score = float(input(f"Nhập điểm vật lý mới cho sinh viên (Điểm cũ là: {find_id["physic_score"]}): "))
            scient_score = float(input(f"Nhập điểm hóa mới cho sinh viên (Điểm cũ là: {find_id["scient_score"]}): "))
            find_id["math_score"] = math_score
            find_id["physic_score"] = physic_score
            find_id["scient_score"] = scient_score
            find_id["avg_score"] = (math_score + physic_score + scient_score) / 3
            if find_id["avg_score"] >= 8.0:
                find_id["rating"] = "Giỏi"
            elif find_id["avg_score"] >= 6.0:
                find_id["rating"] = "Khá"
            elif find_id["avg_score"] >= 4.0:
                find_id["rating"] = "Trung bình"
            else:
                find_id["rating"] = "Kém"
            print("Cập nhật điểm số của sinh viên thành công!!!")
        else:
            print("Không tìm thấy sinh viên có ID này trong danh sách!!!")
            print("\n")
            
# Chức năng 4: Xóa sinh viên
def delete_student():
    print("\n")
    print("-----XÓA SINH VIÊN-----")
    id = input("Nhập ID của sinh viên cần xóa: ")
    for find_id in info_students:
        if id == find_id["id"]:
            print(f"Tên sinh viên là: {find_id["full_name"]}")
            option = input("Bạn có chắc muốn xóa").strip().lower()
            match option:
                case "y":
                    
                    print("Đã xóa sinh viên thành công!!!")
                    break
                case "n":
                    print("Hành động xóa thất bại. Quay trở về MENU chương trình.")
                    continue
                
# Chức năng 5: Tìm kiếm sinh viên
def search_student():
    print("\n")
    print("-----TÌM KIẾM SINH VIÊN-----")
    id = input("Nhập ID của sinh viên cần cập nhật điểm số: ")
    for find_id in info_students:
        if id == find_id["id"]:
            print(f"Tên sinh viên: {find_id["full_name"]}")
            print(f"Điểm toán là: {find_id["math_score"]}")
            print(f"Điểm lý là: {find_id["physic_score"]}")
            print(f"Điểm hóa là: {find_id["scient_score"]}")
            print(f"Xếp loại: {find_id["rating"]}")
            print("\n")
        else:
            print("Không tìm thấy sinh viên có ID này trong danh sách!!!")
            print("\n")
            
# Chức năng 6:
def classify_student():
    excellent = 0
    for find_id in info_students:
        if find_id["avg_score"] >= 8.0:
            excellent += 1
    
    good = 0
    average = 0
    poor = 0
    print("-----PHÂN LOẠI HỌC LỰC-----")
    print(f"Số lượng sinh viên giỏi: {excellent}")
    print(f"Số lượng sinh viên khá: {len(good)}")
    print(f"Số lượng sinh viên trung bình: {len(average)}")
    print(f"Số lượng sinh viên kém: {len(poor)}")
    print("-" * 45)
    
    

    

if __name__ == "__main__":
    while True:
        print("""=======================================
+       PHẦN MỀM QUẢN LÝ ĐIỂM SỐ SINH VIÊN      +
[1]. Hiển thị danh sách sinh viên.
[2]. Tiếp nhận sinh viên.
[3]. Cập nhật kết quả học tập.
[4]. Xóa sinh viên.
[5]. Tìm kiếm sinh viên.
[6]. Thống kê điểm trung bình.
[7]. Phân loại học lực.
[8]. Thoát chương trình.
=======================================""")
        choice = input("Chọn chức năng (1-8): ")
        match choice:
            case "1":
                display_list()
                continue
            
            case "2":
                add_student()
                continue
            
            case "3":
                update_point()
                continue
            
            case "4":
                delete_student()
                continue
            
            case "5":
                search_student()
                continue
            
            case "6":
                classify_student()
                continue
                
            case "8":
                print("Đã thoát chương trình!!!")
                break
            
            case _:
                print("Lựa chọn không hợp lệ!!! Vui lòng chọn chức năng (1-8).")
                print("\n")