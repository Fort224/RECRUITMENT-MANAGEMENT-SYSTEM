import mysql.connector
from faker import Faker
import random

# Sử dụng tiếng Việt để tên ứng viên, công ty sinh ra là tiếng Việt
fake = Faker('vi_VN')

def generate_510_records():
    try:
        # Sử dụng tài khoản admin để có toàn quyền bơm dữ liệu
        conn = mysql.connector.connect(
            host='localhost',
            database='mydb',
            user='admin_user',     # Dùng tài khoản admin bạn đã tạo ở Giai đoạn 4
            password='Admin@123'
        )
        cursor = conn.cursor()
        
        N = 510 # Số lượng yêu cầu cho MỖI bảng
        print(f"🚀 BẮT ĐẦU BƠM {N} DÒNG DỮ LIỆU CHO MỖI BẢNG...")

        # 1. BẢNG EMPLOYERS (Nhà tuyển dụng)
        print("1/5. Đang tạo dữ liệu bảng Employers...")
        sql_emp = "INSERT IGNORE INTO employers (EmployerName, Email, PhoneNumber) VALUES (%s, %s, %s)"
        val_emp = []
        for _ in range(N):
            # Tạo SĐT ngẫu nhiên 10 số bắt đầu bằng 09
            phone = f"09{random.randint(10000000, 99999999)}"
            val_emp.append((fake.company(), fake.unique.company_email(), phone))
        cursor.executemany(sql_emp, val_emp)
        conn.commit()

        # 2. BẢNG JOB POSITIONS (Vị trí công việc)
        print("2/5. Đang tạo dữ liệu bảng Job Positions...")
        # Lấy danh sách ID nhà tuyển dụng vừa tạo
        cursor.execute("SELECT EmployerID FROM employers;")
        emp_ids = [row[0] for row in cursor.fetchall()]
        
        job_titles = ["Software Engineer", "Data Analyst", "HR Manager", "Marketing Specialist", "Sales Executive", "Project Manager"]
        sql_job = "INSERT IGNORE INTO jobpositions (PositionName, Employers_EmployerID) VALUES (%s, %s)"
        val_job = [(random.choice(job_titles), random.choice(emp_ids)) for _ in range(N)]
        cursor.executemany(sql_job, val_job)
        conn.commit()

        # 3. BẢNG CANDIDATES (Ứng viên)
        print("3/5. Đang tạo dữ liệu bảng Candidates...")
        sql_can = "INSERT IGNORE INTO candidates (CandidateName, DateOfBirth, Email, PhoneNumbers) VALUES (%s, %s, %s, %s)"
        val_can = []
        for _ in range(N):
            dob = fake.date_of_birth(minimum_age=18, maximum_age=40)
            phone = f"09{random.randint(10000000, 99999999)}"
            val_can.append((fake.name(), dob, fake.unique.email(), phone))
        cursor.executemany(sql_can, val_can)
        conn.commit()

        # 4. BẢNG APPLICATIONS (Đơn ứng tuyển)
        print("4/5. Đang tạo dữ liệu bảng Applications...")
        cursor.execute("SELECT CandidateID FROM candidates;")
        can_ids = [row[0] for row in cursor.fetchall()]
        cursor.execute("SELECT PositionID FROM jobpositions;")
        job_ids = [row[0] for row in cursor.fetchall()]
        
        statuses = ["Pending", "Reviewed", "Hired", "Rejected"]
        sql_app = "INSERT IGNORE INTO applications (Status, Candidates_CandidateID, JobPositions_PositionID) VALUES (%s, %s, %s)"
        val_app = [(random.choice(statuses), random.choice(can_ids), random.choice(job_ids)) for _ in range(N)]
        cursor.executemany(sql_app, val_app)
        conn.commit()

        # 5. BẢNG INTERVIEWS (Lịch phỏng vấn)
        print("5/5. Đang tạo dữ liệu bảng Interviews...")
        cursor.execute("SELECT ApplicationID FROM applications;")
        app_ids = [row[0] for row in cursor.fetchall()]
        
        results = ["Pass", "Fail", "Pending"]
        sql_int = "INSERT IGNORE INTO interviews (Results, Applications_ApplicationID) VALUES (%s, %s)"
        val_int = [(random.choice(results), random.choice(app_ids)) for _ in range(N)]
        cursor.executemany(sql_int, val_int)
        conn.commit()

        print("\n✅ ĐÃ HOÀN THÀNH BƠM TỔNG CỘNG 2550 DÒNG DỮ LIỆU THÀNH CÔNG!")
        print("Mở MySQL Workbench hoặc chạy file main.py để tận hưởng thành quả.")

    except mysql.connector.Error as err:
        print(f"❌ Lỗi CSDL: {err}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

if __name__ == "__main__":
    # Lưu ý: Reset fake.unique để tránh lỗi hết bộ nhớ email/sđt duy nhất
    fake.unique.clear()
    generate_510_records()