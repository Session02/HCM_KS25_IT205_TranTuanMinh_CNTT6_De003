class Validator:
    # VALIDATE NGƯỜI DÙNG NHẬP KHOẢNG TRỐNG
    @staticmethod
    def check_space(prompt):
        while True:
            value = input (prompt)
            if len(value.strip()) == 0:
                print ("Dữ liệu đầu vào không được để trống!")
            else:
                return value
    
    # VALIDATE NGƯỜI DÙNG NHẬP SAI KIỂU SỐ
    @staticmethod
    def check_num(prompt):
        while True:
            try:
                value = int(Validator.check_space(prompt))
                if value < 0:
                    print ("Dữ liệu đầu vào phải lớn hơn 0!")
                else:
                    return value
            except ValueError:
                print ("Dữ liệu đầu vào không được nhập chữ!")

class CourseRegisnation:
    def __init__(self, id, student_name, course_name, tuition_fee, discount, extra_fee):
        self.id = id
        self.student_name = student_name
        self.course_name = course_name
        self.tuition_fee = tuition_fee
        self.discount = discount
        self.extra_fee = extra_fee
        self.total_fee = 0
        self.fee_type = ""
    
    def calculate_total_fee(self):
        self.total_fee = self.tuition_fee - self.discount + self.extra_fee
        if self.total_fee < 0:
            self.total_fee = 0
    
    def classify_fee(self):
        if self.total_fee < 3000000:
            self.fee_type = "Thấp"
        elif self.total_fee >= 3000000 and self.total_fee < 7000000:
            self.fee_type = "Trung bình"
        elif self.total_fee >= 7000000 and self.total_fee < 15000000:
            self.fee_type = "Cao"
        else:
            self.fee_type = "Rất cao"
    
    def show_list(self):
        print ("="*108)
        print (f"{self.id} | {self.student_name:<15} | Khóa học: {self.course_name:<15} | Học phí: {self.tuition_fee:,} VND | Giảm giá: {self.discount}% | Phụ phí: {self.extra_fee:,} VND")
        print()
        print (f"==> Tổng học phí: {self.total_fee:,} VND | Phân loại học phí: {self.fee_type}")

    @classmethod
    def add_std(cls, list_id : list):
        print()
        print ("=== THÊM SINH VIÊN MỚI ===")
        while True:
            new_id = Validator.check_space("Nhập ID học sinh mới: ")
            if new_id.strip().upper() in list_id:
                print ("ID đã tồn tại!")
            else:
                break
        std_name = Validator.check_space("Nhập tên học sinh mới: ")
        name_course = Validator.check_space("Nhập khóa học: ")
        tuition_fee_input = Validator.check_num("Nhập học phí gốc: ")
        while True:
            discount_input = Validator.check_num("Nhập giảm giá: ")
            if discount_input > tuition_fee_input:
                print ("Giảm giá không được lớn hơn phụ phí gốc!")
            else:
                break
        extra_fee_input = Validator.check_num("Nhập phụ phí: ")
        student_courses = cls(new_id.strip().upper(), std_name.strip().title(), name_course.strip().title(), tuition_fee_input, discount_input, extra_fee_input)
        student_courses.calculate_total_fee()
        student_courses.classify_fee()
        return student_courses


class CourseRegisnationManager:
    def __init__(self):
        self.students : list[CourseRegisnation] = []

    # HIỂN THỊ THÔNG TIN SINH VIÊN
    def display_list(self):
        if len(self.students) == 0:
            print ("Hiện danh sách chưa có sinh viên nào.")
        else:
            print()
            print ("=== DANH SÁCH SINH VIÊN ===")
            for std in self.students:
                std.show_list()
    
    # THÊM SINH VIÊN MỚI
    def add_stdudent(self):
        existing_id = [std.id for std in self.students]
        new_std = CourseRegisnation.add_std(existing_id)
        self.students.append(new_std)
        print ("Thêm sinh viên thành công!")

    # TÌM SINH VIÊN THEO ID
    def find_std_by_id(self):
        if len(self.students) == 0:
            print ("Hiện danh sách chưa có sinh viên nào.")
            return None
        
        id_find = Validator.check_space("Nhập ID sinh viên cần tìm: ")
        for std in self.students:
            if id_find.strip().upper() == std.id:
                return std
        print ("Không tìm thấy ID sinh viên!")
        return None

    # CẬP NHẬT SINH VIÊN
    def update_std(self):
        cur_std = self.find_std_by_id()
        if cur_std:
            print()
            print ("=== CẬP NHẬT THÔNG TIN SINH VIÊN ===")
            cur_std.tuition_fee = Validator.check_num("Nhập học phí gốc mới: ")
            while True:
                cur_std.discount = Validator.check_num("Nhập giảm giá mới: ")
                if cur_std.discount > cur_std.tuition_fee:
                    print ("Giảm giá không được lớn hơn phụ phí gốc!")
                else:
                    break
            cur_std.extra_fee = Validator.check_num("Nhập phụ phí gốc mới: ")
            cur_std.calculate_total_fee()
            cur_std.classify_fee()
            print ("Cập nhật học phí thành công!")
    
    # XÓA SINH VIÊN
    def delete_std(self):
        cur_std = self.find_std_by_id()
        if cur_std:
            print()
            print ("=== XÓA SINH VIÊN ===")
            del_choice = input ("Bạn có chắc muốn xóa đăng ký khóa học này không?: ").strip().upper()
            match del_choice:
                case "Y":
                    self.students.remove(cur_std)
                    print ("Xóa đăng ký khóa học thành công!")
                case "N":
                    print ("Đã hủy thao tác xóa!")
                case _:
                    print ("Lựa chọn không hợp lệ!")
    
    # TÌM SINH VIÊN THEO TÊN HOẶC KHÓA HỌC
    def find_name_or_course(self):
        if len(self.students) == 0:
            print ("Hiện danh sách chưa có sinh viên nào.")
            return None
        
        name_find = Validator.check_space("Nhập tên sinh viên hoặc khóa học cần tìm: ").strip().lower()
        list_found = []
        found = False
        for std in self.students:
            if name_find in std.student_name.lower() or name_find in std.course_name.lower():
                found = True
                list_found.append(std)
        if found == False:
            print ("Không tìm thấy đăng ký khóa học phù hợp!")
            return None
        else:
            return list_found
    
    # KẾT QUẢ SAU KHI TÌM THẤY
    def show_result_after_find(self):
        cur_std = self.find_name_or_course()
        if cur_std:
            print()
            print ("=== DANH SÁCH SINH VIÊN TÌM THẤY ===")
            for std in cur_std:
                print (f"{std.student_name:<10} - {std.course_name}")


def menu():
    print (""" 
===================== MENU =====================
1. Hiển thị danh sách danh sách đăng ký khóa học
2. Thêm đăng ký khóa học mới
3. Cập nhật học phí
4. Xóa đăng ký khóa học
5. Tìm kiếm đăng ký
6. Thoát
================================================""")

def main():
    course_manager = CourseRegisnationManager()
    students_list = [
        CourseRegisnation("HS01", "Tran Thi D", "Python", 4000000, 4, 0),
        CourseRegisnation("HS02", "Tran Thi M", "JavaScript", 5000000, 0, 0)
    ]
    for std in students_list:
        std.calculate_total_fee()
        std.classify_fee()
        course_manager.students.append(std)

    while True:
        menu()
        choice = input ("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                course_manager.display_list()
            case "2":
                course_manager.add_stdudent()
            case "3":
                course_manager.update_std()
            case "4":
                course_manager.delete_std()
            case "5":
                course_manager.show_result_after_find()
            case "6":
                print ("Cảm ơn bạn đã sử dụng hệ thống quả lý khóa học!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")
main()