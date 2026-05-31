# Nhập số lượng phiếu đăng ký
registration_count = int(input("Nhập số lượng phiếu đăng ký: "))

# Kiểm tra số lượng hợp lệ
if registration_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    # Xử lý từng phiếu đăng ký
    for i in range(registration_count):
        registration_data = input(f"Nhập phiếu đăng ký {i + 1}: ")

        # Tách dữ liệu
        parts = registration_data.split("|")

        # Kiểm tra đủ 4 phần dữ liệu
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        # Chuẩn hóa dữ liệu
        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        # Kiểm tra email
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        # Kiểm tra mã học viên
        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        # Tạo mã xác nhận
        confirmation_code = (
            student_code +
            "_" +
            course_name.upper().replace(" ", "-")
        )

        # In kết quả
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirmation_code)