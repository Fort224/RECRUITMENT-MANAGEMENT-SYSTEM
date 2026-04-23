import mysql.connector
from mysql.connector import Error
from datetime import datetime

def create_connection():
    """Hàm thiết lập kết nối đến MySQL Database"""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='mydb',      
            user='hr_staff',      
            password='Hr@123'     
        )
        return connection
    except Error as e:
        print(f"❌ Lỗi khi kết nối tới MySQL: {e}")
        return None

def view_candidates(connection):
    """Chức năng 1: Lấy và in ra danh sách ứng viên"""
    try:
        cursor = connection.cursor()
        # Dùng tên cột PhoneNumbers (có 's') theo đúng schema của bạn
        cursor.execute("SELECT CandidateID, CandidateName, Email, PhoneNumbers FROM candidates;")
        records = cursor.fetchall() # Lấy toàn bộ kết quả
        
        print("\n" + "-" * 75)
        print(f"{'ID':<5} | {'Tên Ứng Viên':<25} | {'Email':<25} | {'Số Điện Thoại'}")
        print("-" * 75)
        
        for row in records:
            # row[0] là ID, row[1] là Tên, ...
            print(f"{row[0]:<5} | {row[1]:<25} | {row[2]:<25} | {row[3]}")
            
    except Error as e:
        print(f"❌ Lỗi truy vấn: {e}")

def add_candidate(connection):
    """Chức năng 2: Thêm một ứng viên mới"""
    try:
        cursor = connection.cursor()
        print("\n--- NHẬP THÔNG TIN ỨNG VIÊN MỚI ---")
        name = input("Tên ứng viên: ")
        
        # --- ĐOẠN MÃ SỬA LỖI NGÀY THÁNG ---
        while True:
            dob_input = input("Ngày sinh (YYYY-MM-DD): ")
            try:
                # Kiểm tra xem có đúng định dạng không
                datetime.strptime(dob_input, '%Y-%m-%d')
                dob = dob_input
                break # Nếu đúng định dạng thì thoát vòng lặp
            except ValueError:
                print("❌ Lỗi: Định dạng ngày tháng không hợp lệ! Vui lòng nhập theo định dạng YYYY-MM-DD (Ví dụ: 2006-07-16)")
        # ----------------------------------

        email = input("Email: ")
        phone = input("Số điện thoại: ")

        sql = "INSERT INTO candidates (CandidateName, DateOfBirth, Email, PhoneNumbers) VALUES (%s, %s, %s, %s)"
        val = (name, dob, email, phone)

        cursor.execute(sql, val)
        connection.commit()
        print(f"\n✅ Đã thêm thành công ứng viên '{name}' vào cơ sở dữ liệu!")

    except Error as e:
        print(f"❌ Lỗi khi thêm dữ liệu (Có thể Email/SĐT đã bị trùng): {e}")
        
def generate_report(connection):
    """Chức năng 3: Xuất báo cáo kết quả phỏng vấn đầy đủ"""
    try:
        cursor = connection.cursor()
        # Gọi View mới (đã dùng LEFT JOIN)
        cursor.execute("SELECT CandidateName, PositionName, Results FROM View_Interview_Results;")
        records = cursor.fetchall()

        print("\n" + "=" * 75)
        print(f"{'Tên Ứng Viên':<25} | {'Vị Trí':<20} | {'Kết Quả'}")
        print("-" * 75)

        # Khởi tạo các bộ đếm
        counts = {'Pass': 0, 'Fail': 0, 'Pending': 0, 'Not Scheduled': 0}

        for row in records:
            name, pos, res = row
            print(f"{name:<25} | {pos:<20} | {res}")
            
            # Tăng bộ đếm tương ứng
            if res in counts:
                counts[res] += 1
            else:
                counts['Not Scheduled'] += 1

        print("-" * 75)
        print(f"📌 THỐNG KÊ CHI TIẾT:")
        print(f"   - Đậu: {counts['Pass']} | Trượt: {counts['Fail']}")
        print(f"   - Đang chờ: {counts['Pending']} | Chưa lên lịch: {counts['Not Scheduled']}")
        print("=" * 75)

    except Error as e:
        print(f"❌ Lỗi khi tải báo cáo: {e}")

def search_candidate(connection):
    """Chức năng: Tìm kiếm ứng viên theo Tên, Email hoặc Số điện thoại"""
    try:
        cursor = connection.cursor()
        print("\n--- TÌM KIẾM ỨNG VIÊN ---")
        keyword = input("Nhập tên, email hoặc số điện thoại cần tìm: ")

        # Dùng toán tử LIKE và % để tìm kiếm chứa từ khóa (không cần gõ chính xác 100%)
        sql = """SELECT CandidateID, CandidateName, Email, PhoneNumbers 
                 FROM candidates 
                 WHERE CandidateName LIKE %s OR Email LIKE %s OR PhoneNumbers LIKE %s"""
        
        # Thêm % vào trước và sau từ khóa
        val = (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")

        cursor.execute(sql, val)
        records = cursor.fetchall()

        if not records:
            print(f"❌ Không tìm thấy ứng viên nào phù hợp với từ khóa '{keyword}'!")
        else:
            print("\n" + "-" * 85)
            print(f"{'ID':<5} | {'Tên Ứng Viên':<25} | {'Email':<30} | {'Số Điện Thoại'}")
            print("-" * 85)
            for row in records:
                print(f"{row[0]:<5} | {row[1]:<25} | {row[2]:<30} | {row[3]}")

    except Error as e:
        print(f"❌ Lỗi tìm kiếm: {e}")

def update_candidate(connection):
    """Chức năng: Cập nhật thông tin ứng viên"""
    try:
        cursor = connection.cursor()
        print("\n--- CẬP NHẬT THÔNG TIN ỨNG VIÊN ---")
        candidate_id = input("Nhập ID của ứng viên cần cập nhật (Xem ID ở chức năng 1): ")

        # Kiểm tra xem ID có tồn tại không trước khi cập nhật
        cursor.execute("SELECT CandidateName FROM candidates WHERE CandidateID = %s", (candidate_id,))
        record = cursor.fetchone()
        
        if not record:
            print("❌ Lỗi: Không tìm thấy ứng viên với ID này!")
            return

        print(f"Đang cập nhật cho ứng viên: {record[0]}")
        print("(Mẹo: Nếu không muốn thay đổi mục nào, hãy nhấn Enter để bỏ qua)")
        
        new_name = input("Nhập Tên mới: ")
        new_phone = input("Nhập Số điện thoại mới: ")

        # Xây dựng câu lệnh UPDATE động tùy theo việc người dùng nhập gì
        updates = []
        values = []

        if new_name.strip(): # Nếu có nhập tên mới
            updates.append("CandidateName = %s")
            values.append(new_name)
        if new_phone.strip(): # Nếu có nhập sđt mới
            updates.append("PhoneNumbers = %s")
            values.append(new_phone)

        if not updates:
            print("⚠️ Bạn đã không nhập thông tin mới nào. Hủy cập nhật.")
            return

        # Ghép chuỗi SQL hoàn chỉnh
        sql = f"UPDATE candidates SET {', '.join(updates)} WHERE CandidateID = %s"
        values.append(candidate_id) # Thêm ID vào cuối danh sách giá trị

        cursor.execute(sql, tuple(values))
        connection.commit()
        print("✅ Đã cập nhật thông tin thành công!")

    except Error as e:
        print(f"❌ Lỗi khi cập nhật dữ liệu: {e}")
        
def main():
    """Hàm chạy menu chính của chương trình"""
    conn = create_connection()
    if not conn or not conn.is_connected():
        return

    while True:
        print("\n" + "="*50)
        print(" HỆ THỐNG QUẢN LÝ TUYỂN DỤNG (Dành cho HR)")
        print("="*50)
        print("1. Xem danh sách ứng viên")
        print("2. Thêm ứng viên mới")
        print("0. Thoát chương trình")
        print("="*50)

        choice = input("Vui lòng chọn chức năng (0-2): ")

        if choice == '1':
            view_candidates(conn)
        elif choice == '2':
            add_candidate(conn)
        elif choice == '0':
            print("Đang đóng kết nối an toàn...")
            conn.close()
            print("Tạm biệt!")
            break
        else:
            print("❌ Lựa chọn không hợp lệ, vui lòng gõ số từ 0 đến 2.")
if __name__ == '__main__':
    # Các dòng bên dưới này PHẢI được thụt vào 4 khoảng trắng so với 'if'
    def main():
        conn = create_connection()
        if not conn or not conn.is_connected():
            return

        while True:
         print("\n" + "="*50)
         print(" HỆ THỐNG QUẢN LÝ TUYỂN DỤNG (HR STAFF)")
         print("="*50)
         print("1. Xem danh sách ứng viên")
         print("2. Thêm ứng viên mới")
         print("3. Tìm kiếm ứng viên (Search)")         # <--- Chức năng mới
         print("4. Cập nhật thông tin (Update)")       # <--- Chức năng mới
         print("5. Xuất báo cáo kết quả phỏng vấn")    # <--- Số 3 cũ đổi thành số 5
         print("0. Thoát chương trình")
         print("="*50)

         choice = input("Vui lòng chọn chức năng (0-5): ")

         if choice == '1':
            view_candidates(conn)
         elif choice == '2':
            add_candidate(conn)
         elif choice == '3':
            search_candidate(conn)  # Gọi hàm tìm kiếm
         elif choice == '4':
            update_candidate(conn)  # Gọi hàm cập nhật
         elif choice == '5':
            generate_report(conn)   # Gọi hàm báo cáo
         elif choice == '0':
            print("Đang đóng kết nối an toàn...")
            conn.close()
            print("Tạm biệt!")
            break
         else:
            print("❌ Lựa chọn không hợp lệ, vui lòng gõ số từ 0 đến 5.")
    main()