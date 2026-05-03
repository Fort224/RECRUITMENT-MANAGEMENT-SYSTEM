import mysql.connector
from mysql.connector import Error
from datetime import datetime

def view_candidates(connection):
    """Chức năng 1: Lấy và in ra danh sách ứng viên"""
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT CandidateID, CandidateName, Email, PhoneNumbers FROM candidates;")
        records = cursor.fetchall() # Lấy toàn bộ kết quả
        
        print("\n" + "-" * 75)
        print(f"{'ID':<5} | {'Tên Ứng Viên':<25} | {'Email':<25} | {'Số Điện Thoại'}")
        print("-" * 75)
        
        for row in records:
            print(f"{row[0]:<5} | {row[1]:<25} | {row[2]:<25} | {row[3]}")
            
    except Error as e:
        print(f"❌ Lỗi truy vấn: {e}")

def add_candidate(connection):
    """Chức năng 2: Thêm một ứng viên mới"""
    try:
        cursor = connection.cursor()
        print("\n--- NHẬP THÔNG TIN ỨNG VIÊN MỚI ---")
        name = input("Tên ứng viên: ")

        while True:
            dob_input = input("Ngày sinh (YYYY-MM-DD): ")
            try:
                datetime.strptime(dob_input, '%Y-%m-%d')
                dob = dob_input
                break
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
def generate_advanced_reports(connection):
    """Chức năng: Xuất báo cáo thống kê chuyên sâu theo yêu cầu của đề bài"""
    print("\n" + "="*70)
    print(" 📊 BÁO CÁO THỐNG KÊ CHUYÊN SÂU (DASHBOARD) ")
    print("="*70)
    
    try:
        cursor = connection.cursor()

        print("\n📌 1. SỐ LƯỢNG ỨNG VIÊN (Candidate Volumes):")
        sql_vol = """
            SELECT j.PositionName, COUNT(a.ApplicationID) as Vol
            FROM jobpositions j
            LEFT JOIN applications a ON j.PositionID = a.JobPositions_PositionID
            GROUP BY j.PositionName
            ORDER BY Vol DESC;
        """
        cursor.execute(sql_vol)
        records_vol = cursor.fetchall()
        print(f"{'Vị trí tuyển dụng':<30} | {'Số đơn nộp'}")
        print("-" * 50)
        for row in records_vol:
            print(f"{row[0]:<30} | {row[1]} ứng viên")

        print("\n📌 2. TỈ LỆ ĐẬU PHỎNG VẤN (Interview Pass Rates):")
        sql_pass = """
            SELECT 
                j.PositionName, 
                COUNT(i.Results) as TotalInterviews,
                SUM(CASE WHEN i.Results = 'Pass' THEN 1 ELSE 0 END) as PassCount
            FROM jobpositions j
            JOIN applications a ON j.PositionID = a.JobPositions_PositionID
            JOIN interviews i ON a.ApplicationID = i.Applications_ApplicationID
            GROUP BY j.PositionName;
        """
        cursor.execute(sql_pass)
        records_pass = cursor.fetchall()
        print(f"{'Vị trí tuyển dụng':<30} | {'Tổng PV':<8} | {'Đậu':<5} | {'Tỉ lệ (%)'}")
        print("-" * 65)
        for row in records_pass:
            pos_name, total, passed = row
            rate = (passed / total * 100) if total > 0 else 0
            print(f"{pos_name:<30} | {total:<8} | {passed:<5} | {rate:.1f}%")

        print("\n📌 3. TỔNG QUAN PHỄU TUYỂN DỤNG (Hiring Trends):")
        sql_trend = """
            SELECT Status, COUNT(ApplicationID) 
            FROM applications 
            GROUP BY Status
            ORDER BY COUNT(ApplicationID) DESC;
        """
        cursor.execute(sql_trend)
        records_trend = cursor.fetchall()
        print(f"{'Trạng thái đơn (Status)':<25} | {'Số lượng'}")
        print("-" * 50)
        for row in records_trend:
            print(f"{row[0]:<25} | {row[1]} đơn")

        print("="*70)

    except Error as e:
        print(f"❌ Lỗi truy xuất báo cáo: {e}")
def search_candidate(connection):
    """Chức năng: Tìm kiếm ứng viên theo Tên, Email hoặc Số điện thoại"""
    try:
        cursor = connection.cursor()
        print("\n--- TÌM KIẾM ỨNG VIÊN ---")
        keyword = input("Nhập tên, email hoặc số điện thoại cần tìm: ")

        sql = """SELECT CandidateID, CandidateName, Email, PhoneNumbers 
                 FROM candidates 
                 WHERE CandidateName LIKE %s OR Email LIKE %s OR PhoneNumbers LIKE %s"""
        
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

        cursor.execute("SELECT CandidateName FROM candidates WHERE CandidateID = %s", (candidate_id,))
        record = cursor.fetchone()
        
        if not record:
            print("❌ Lỗi: Không tìm thấy ứng viên với ID này!")
            return

        print(f"Đang cập nhật cho ứng viên: {record[0]}")
        print("(Mẹo: Nếu không muốn thay đổi mục nào, hãy nhấn Enter để bỏ qua)")
        
        new_name = input("Nhập Tên mới: ")
        new_phone = input("Nhập Số điện thoại mới: ")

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

        sql = f"UPDATE candidates SET {', '.join(updates)} WHERE CandidateID = %s"
        values.append(candidate_id) # Thêm ID vào cuối danh sách giá trị

        cursor.execute(sql, tuple(values))
        connection.commit()
        print("✅ Đã cập nhật thông tin thành công!")

    except Error as e:
        print(f"❌ Lỗi khi cập nhật dữ liệu: {e}")
def view_jobs(connection):
    """Chức năng: Xem danh sách các vị trí công việc"""
    try:
        cursor = connection.cursor()
        sql = """
            SELECT j.PositionID, j.PositionName, e.EmployerName 
            FROM jobpositions j
            JOIN employers e ON j.Employers_EmployerID = e.EmployerID;
        """
        cursor.execute(sql)
        records = cursor.fetchall()
        
        print("\n" + "-" * 75)
        print(f"{'ID':<5} | {'Vị Trí Công Việc':<30} | {'Công Ty / Phòng Ban'}")
        print("-" * 75)
        
        for row in records:
            print(f"{row[0]:<5} | {row[1]:<30} | {row[2]}")
            
    except Error as e:
        print(f"❌ Lỗi truy vấn: {e}")

def add_job(connection):
    """Chức năng: Thêm một vị trí tuyển dụng mới"""
    try:
        cursor = connection.cursor()
        print("\n--- THÊM VỊ TRÍ TUYỂN DỤNG MỚI ---")
        job_name = input("Nhập tên vị trí (VD: Data Engineer): ")
        
        print("\nDanh sách Công ty/Phòng ban hiện có:")
        cursor.execute("SELECT EmployerID, EmployerName FROM employers LIMIT 10;")
        employers = cursor.fetchall()
        for emp in employers:
            print(f" - ID: {emp[0]} | Tên: {emp[1]}")
            
        emp_id = input("\nNhập ID Công ty/Phòng ban đăng tuyển vị trí này: ")

        sql = "INSERT INTO jobpositions (PositionName, Employers_EmployerID) VALUES (%s, %s)"
        cursor.execute(sql, (job_name, emp_id))
        connection.commit()
        
        print(f"✅ Đã thêm vị trí '{job_name}' thành công!")

    except Error as e:
        print(f"❌ Lỗi khi thêm dữ liệu (Kiểm tra lại ID Công ty): {e}")
def view_applications(connection):
    """Chức năng: Xem danh sách tất cả các đơn ứng tuyển"""
    try:
        cursor = connection.cursor()
        sql = """
            SELECT a.ApplicationID, c.CandidateName, j.PositionName, a.Status
            FROM applications a
            JOIN candidates c ON a.Candidates_CandidateID = c.CandidateID
            JOIN jobpositions j ON a.JobPositions_PositionID = j.PositionID;
        """
        cursor.execute(sql)
        records = cursor.fetchall()
        
        print("\n" + "-" * 80)
        print(f"{'ID Đơn':<8} | {'Ứng Viên':<25} | {'Vị Trí':<25} | {'Trạng Thái'}")
        print("-" * 80)
        for row in records:
            print(f"{row[0]:<8} | {row[1]:<25} | {row[2]:<25} | {row[3]}")
    except Error as e:
        print(f"❌ Lỗi: {e}")

def update_interview_result(connection):
    """Chức năng: Cập nhật kết quả phỏng vấn (Chỉ dành cho Interviewer)"""
    try:
        cursor = connection.cursor()
        print("\n--- CẬP NHẬT KẾT QUẢ PHỎNG VẤN ---")
        app_id = input("Nhập ID Đơn ứng tuyển (Xem ở chức năng 1): ")
        
        print("Các kết quả hợp lệ: Pass, Fail, Pending")
        new_result = input("Nhập kết quả phỏng vấn: ").strip()

        sql = "UPDATE interviews SET Results = %s WHERE Applications_ApplicationID = %s"
        cursor.execute(sql, (new_result, app_id))
        
        if cursor.rowcount == 0:
             print(f"⚠️ Không tìm thấy lịch phỏng vấn cho Đơn số {app_id} hoặc chưa có dữ liệu.")
        else:
             connection.commit()
             print(f"✅ Đã chốt kết quả '{new_result}' cho Đơn ứng tuyển số {app_id}!")
    except Error as e:
        print(f"❌ Lỗi cập nhật: {e}")                
def login():
    """Màn hình đăng nhập hệ thống"""
    print("\n" + "="*50)
    print(" 🔐 HỆ THỐNG QUẢN LÝ TUYỂN DỤNG ")
    print("="*50)
    print("Các tài khoản có sẵn:")
    print("- HR: hr_staff / Hr@123")
    print("- Người phỏng vấn: interviewer / Int@123")
    print("- Quản trị viên: admin_user / Admin@123")
    print("-" * 50)
    
    username = input("Tên đăng nhập: ")
    password = input("Mật khẩu: ")

    try:
        conn = mysql.connector.connect(
            host='localhost',
            database='mydb',
            user=username,
            password=password
        )
        return conn, username
    except Error as e:
        print(f"\n❌ Sai tài khoản hoặc mật khẩu. Lỗi: {e}")
        return None, None

def hr_menu(conn):
    """Menu dành riêng cho HR Staff"""
    while True:
        print("\n" + "="*40)
        print(" BẢNG ĐIỀU KHIỂN CỦA HR (HR DASHBOARD)")
        print("="*40)
        print("1. Xem danh sách ứng viên")
        print("2. Thêm ứng viên mới")
        print("3. Tìm kiếm ứng viên")
        print("4. Cập nhật thông tin ứng viên")
        print("5. Xuất báo cáo thống kê chuyên sâu (Dashboard)")
        print("0. Đăng xuất")
        
        choice = input("Chọn chức năng (0-5): ")
        if choice == '1': view_candidates(conn)
        elif choice == '2': add_candidate(conn)
        elif choice == '3': search_candidate(conn)
        elif choice == '4': update_candidate(conn)
        elif choice == '5': generate_advanced_reports(conn)
        elif choice == '0':
            print("Đang đăng xuất...")
            break
        else: print("❌ Lựa chọn không hợp lệ.")

def interviewer_menu(conn): 
    """Menu dành riêng cho Người phỏng vấn"""
    while True:
        print("\n" + "="*40)
        print(" GÓC NGƯỜI PHỎNG VẤN (INTERVIEWER) ")
        print("="*40)
        print("1. Xem danh sách đơn ứng tuyển")
        print("2. Cập nhật kết quả phỏng vấn")
        print("0. Đăng xuất")
        
        choice = input("Chọn chức năng (0-2): ")
        if choice == '1': 
            view_applications(conn)
        elif choice == '2': 
            update_interview_result(conn)
        elif choice == '0':
            print("Đang đăng xuất...")
            break
        else: print("❌ Lựa chọn không hợp lệ.")

def main():
    while True:
        conn, role = login()
        if conn and conn.is_connected():
            print(f"\n✅ Đăng nhập thành công! Chào mừng {role}.")
            
            if role == 'hr_staff':
                hr_menu(conn)
            elif role == 'interviewer':
                interviewer_menu(conn)
            elif role == 'admin_user':
                print("\n[Admin có thể dùng chung menu với HR hoặc thêm chức năng sao lưu DB tại đây]")
                hr_menu(conn)
                
            conn.close()
        
        retry = input("\nBạn có muốn đăng nhập bằng tài khoản khác không? (y/n): ")
        if retry.lower() != 'y':
            print("Tạm biệt!")
            break

if __name__ == '__main__':
    main()