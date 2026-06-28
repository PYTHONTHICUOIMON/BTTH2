class Student:
    def __init__(self, student_id, name, theory_score, practice_score, assignment_score):
        self.id = student_id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score
        
        # Các thuộc tính này không nhập từ bàn phím mà tự động tính toán
        self.average_score = 0.0
        self.academic_type = ""
        
        self.calculate_average()
        self.classify_academic()

    def calculate_average(self):
        """Tính và cập nhật điểm tổng kết (làm tròn 2 chữ số thập phân)"""
        avg = (self.theory_score * 0.4) + (self.practice_score * 0.4) + (self.assignment_score * 0.2)
        self.average_score = round(avg, 2)

    def classify_academic(self):
        """Phân loại và cập nhật học lực dựa trên điểm tổng kết"""
        if self.average_score < 5.0:
            self.academic_type = "Yếu"
        elif 5.0 <= self.average_score < 6.5:
            self.academic_type = "Trung bình"
        elif 6.5 <= self.average_score < 8.0:
            self.academic_type = "Khá"
        else:
            self.academic_type = "Giỏi"


class StudentManager:
    def __init__(self):
        self.students = []
    
    def is_duplicate_id(self, student_id):
        """Kiểm tra mã sinh viên đã tồn tại chưa"""
        for s in self.students:
            if s.id == student_id:
                return True
        return False

    def add_student(self):
        print("\n--- THÊM SINH VIÊN MỚI ---")
        while True:
            student_id = input("Nhập mã sinh viên: ").strip()
            if not student_id:
                print("Lỗi: Mã sinh viên không được để trống!")
                continue
            if self.is_duplicate_id(student_id):
                print("Lỗi: Mã sinh viên đã tồn tại, vui lòng nhập mã khác!")
                continue
            break
            
        while True:
            name = input("Nhập họ tên sinh viên: ").strip()
            if not name:
                print("Lỗi: Họ tên không được để trống!")
                continue
            break
            
        theory_score = get_valid_score("Nhập điểm lý thuyết: ")
        practice_score = get_valid_score("Nhập điểm thực hành: ")
        assignment_score = get_valid_score("Nhập điểm bài tập: ")
        
        # Khởi tạo đối tượng Student (Tự động tính điểm và xếp loại)
        new_student = Student(student_id, name, theory_score, practice_score, assignment_score)
        self.students.append(new_student)
        print("Thêm sinh viên thành công!")

    def show_all(self, student_list=None):
        print("\n--- DANH SÁCH SINH VIÊN ---")
        target_list = student_list if student_list is not None else self.students
        
        if not target_list:
            print("Danh sách sinh viên đang rỗng!")
            return
        
        # Căn lề hiển thị dạng bảng f-string
        print(f"{'Mã SV':<10} | {'Họ Tên':<20} | {'Lý thuyết':<10} | {'Thực hành':<10} | {'Bài tập':<10} | {'Tổng kết':<10} | {'Học lực':<10}")
        print("-" * 95)
        for s in target_list:
            print(f"{s.id:<10} | {s.name:<20} | {s.theory_score:<10} | {s.practice_score:<10} | {s.assignment_score:<10} | {s.average_score:<10} | {s.academic_type:<10}")

    def update_student(self):
        print("\n--- CẬP NHẬT ĐIỂM SINH VIÊN ---")
        student_id = input("Nhập mã sinh viên cần cập nhật: ").strip()
        for s in self.students:
            if s.id == student_id:
                s.theory_score = get_valid_score("Nhập điểm lý thuyết mới: ")
                s.practice_score = get_valid_score("Nhập điểm thực hành mới: ")
                s.assignment_score = get_valid_score("Nhập điểm bài tập mới: ")
                
                # Tính lại điểm và xếp loại
                s.calculate_average()
                s.classify_academic()
                print("Cập nhật điểm sinh viên thành công!")
                return
                
        print("Không tìm thấy sinh viên cần cập nhật!")

    def delete_student(self):
        print("\n--- XÓA SINH VIÊN ---")
        student_id = input("Nhập mã sinh viên cần xóa: ").strip()
        for i, s in enumerate(self.students):
            if s.id == student_id:
                confirm = input("Bạn có chắc muốn xóa sinh viên này không? (Y/N): ").strip().lower()
                if confirm == 'y':
                    del self.students[i]
                    print("Xóa sinh viên thành công!")
                elif confirm == 'n':
                    print("Đã hủy thao tác xóa!")
                else:
                    print("Lựa chọn không hợp lệ!")
                return
                
        print("Không tìm thấy sinh viên cần xóa!")

    def search_student(self):
        print("\n--- TÌM KIẾM SINH VIÊN ---")
        keyword = input("Nhập tên sinh viên cần tìm: ").strip().lower()
        
        # Tìm kiếm gần đúng (substring) và không phân biệt hoa thường
        result = [s for s in self.students if keyword in s.name.lower()]
        
        if result:
            self.show_all(result)
        else:
            print("Không tìm thấy sinh viên phù hợp!")


# Các hàm tiện ích (Clean code - tách biệt logic nhập liệu và menu)
def get_valid_score(prompt):
    """Hàm hỗ trợ nhập và validate điểm số (0 - 10)"""
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= 10:
                return score
            else:
                print("Lỗi: Điểm phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Lỗi: Sai kiểu dữ liệu! Vui lòng nhập một số hợp lệ.")

def show_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm sinh viên mới")
    print("3. Cập nhật điểm sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Thoát")
    print("=====================================")

def main():
    manager = StudentManager()
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            manager.show_all()
        elif choice == '2':
            manager.add_student()
        elif choice == '3':
            manager.update_student()
        elif choice == '4':
            manager.delete_student()
        elif choice == '5':
            manager.search_student()
        elif choice == '6':
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý sinh viên!")
            break
        else:
            print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6!")

# Điểm khởi chạy chương trình
if __name__ == '__main__':
    main()