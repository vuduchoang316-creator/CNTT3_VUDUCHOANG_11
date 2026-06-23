class TutoringClass:
    def __init__(self,id,class_name,teacher_name,tuition_fee,student_count,operating_cost):
        self.id = id 
        self.class_name = class_name
        self.teacher_name = teacher_name
        self.tuition_fee = tuition_fee
        self.student_count = student_count
        self.operating_cost = operating_cost
        self.total_revenue = 0
        self.revenue_type = ''
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        self.total_revenue = self.tuition_fee * self.student_count - self.operating_cost
        return self.total_revenue

    def classify_revenue(self):
        if self.total_revenue > 30000000:
            self.revenue_type = "Tốt"
        elif self.total_revenue >= 10000000:
            self.revenue_type = 'Ổn định'
        elif self.total_revenue >= 0:
            self.revenue_type = 'Thấp'
        else:
            self.revenue_type = 'Lỗ'
        return self.revenue_type



class TutoringClassManager:
    def __init__(self):
        self.classes = []
    
    def check_id(self,input_id):
        for i , value in enumerate(self.classes):
            if input_id == value.id:
                return i 
        return -1
    
    def add_class(self):
        input_id = input("Nhập mã lớp học: ").strip().upper()
        if not input_id:
            print("Mã lớp không hợp lệ")
            return
        if self.check_id(input_id) != -1:
            print("Mã lớp đã tồn tại")
            return
        
        input_name_class = input("Nhập tên lớp học: ").strip().upper()
        if not input_name_class:
            print("Tên lớp không hợp lệ (không để trống)")
            return 
        
        input_teacher_name = input("Nhập tên giáo viên: ").strip().title()
        if not input_teacher_name:
            print("Tên giáo viên không hợp lệ (không để trống)")
            return 
        
        try:
            input_tuition_fee = float(input("Nhập học phí: "))
            if input_tuition_fee < 0:
                print("Tiền học phí không hợp lệ (không < 0)")
                return 
        except ValueError:
            print("Tiền học phí không hợp lệ")
            return 
        try:
            input_student_count = int(input("Nhập số lượng học viên: "))
            if input_student_count < 0 or input_student_count > 100 :
                print("Số lượng học viên không hợp lệ (không < 0 hoặc > 100)")
                return 
        except ValueError:
            print("Số lượng học viên không hợp lệ")
            return

        try:
            input_operating_cost = float(input("Nhập chi phí vận hành lớp: "))
            if input_operating_cost < 0:
                print("Chi phí vận hành không hợp lệ (không < 0)")
                return 
        except ValueError:
            print("Chi phí vận hành không hợp lệ")
            return 
        new_class = TutoringClass(input_id,input_name_class,input_teacher_name,input_tuition_fee,input_student_count,input_operating_cost)
        self.classes.append(new_class)
        print("Thêm lớp mới thành công")
        

    def show_all(self):
        if not self.classes:
            print("Danh sách lớp học hiện đang trống")
            return 
        print("Danh sách lớp học")
        print(f"{'Mã lớp':<10} | {'Tên lớp':<10} | {'Tên giáo viên' :<20} | {'Học phí/sinh viên':<20} | {'Số lượng học viên' :<20} | {'Chi phí vận hành' :<20} | {'Doanh thu lớp': <15} | {'Phân loại doanh thu'}")
        for value in self.classes:
            print(f"{value.id :<10} | {value.class_name :<10} | {value.teacher_name :<20} | {value.tuition_fee :<20} | {value.student_count:<20} | {value.operating_cost:<20} | {value.total_revenue:<15,} | {value.revenue_type}")

    def update_class(self):
        input_id = input("Nhập mã lớp học: ").strip().upper()
        if not input_id:
            print("Mã lớp không hợp lệ")
            return
        if self.check_id(input_id) == -1:
            print("Không tìm thấy lớp học cần cập nhật!")
            return
        i = self.check_id(input_id)
        try:
            input_tuition_fee = float(input("Nhập học phí: "))
            if input_tuition_fee < 0:
                print("Tiền học phí không hợp lệ (không < 0)")
                return 
        except ValueError:
            print("Tiền học phí không hợp lệ")
            return 
        try:
            input_student_count = int(input("Nhập số lượng học viên: "))
            if input_student_count < 0 or input_student_count > 100 :
                print("Số lượng học viên không hợp lệ (không < 0 hoặc > 100)")
                return 
        except ValueError:
            print("Số lượng học viên không hợp lệ")
            return

        try:
            input_operating_cost = float(input("Nhập chi phí vận hành lớp: "))
            if input_operating_cost < 0:
                print("Chi phí vận hành không hợp lệ (không < 0)")
                return 
        except ValueError:
            print("Chi phí vận hành không hợp lệ")
            return 
        self.classes[i] = TutoringClass(self.classes[i].id,self.classes[i].class_name,self.classes[i].teacher_name,input_tuition_fee,input_student_count,input_operating_cost)
        print("Cập nhật thành công")


    def delete_class(self):
        input_id = input("Nhập mã lớp học: ").strip().upper()
        if not input_id:
            print("Mã lớp không hợp lệ")
            return
        if self.check_id(input_id) == -1:
            print("Không tìm thấy lớp học cần xóa!")
            return
        i = self.check_id(input_id)
        choice = input("Bạn có chắc muốn xóa lớp học này không? (Y/N): ").strip().upper()
        if choice == 'Y':
            self.classes.pop(i)
            print(f"Xóa lớp học có mã lớp {input_id} thành công")
            return
        elif choice == 'N':
            print("Thao tác xóa đã bị hủy")
            return
        else:
            print("Lựa chọn không hợp lệ")
            return
        

    def search_class(self):
        input_name = input("Nhập tên lớp học: ").strip().upper()
        found_class = []
        for value in self.classes:
            if input_name in value.class_name.upper():
                found_class.append(value)
        if not found_class:
            print(" Không tìm thấy lớp học phù hợp!")
            return 
        print("Danh sách lớp học")
        print(f"{'Mã lớp':<10} | {'Tên lớp':<10} | {'Tên giáo viên' :<20} | {'Học phí/sinh viên':<20} | {'Số lượng học viên' :<20} | {'Chi phí vận hành' :<20} | {'Doanh thu lớp': <15} | {'Phân loại doanh thu'}")
        for value in found_class:
            print(f"{value.id :<10} | {value.class_name :<10} | {value.teacher_name :<20} | {value.tuition_fee :<20} | {value.student_count:<20} | {value.operating_cost:<20} | {value.total_revenue:<15,} | {value.revenue_type}")


def main():
    classes = TutoringClassManager()
    while True:
        print("""
1. Hiển thị danh sách lớp học
2. Thêm lớp học mới
3. Cập nhật lớp học
4. Xóa lớp học
5. Tìm kiếm lớp học
6. Thoát
    """)
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case '1':
                classes.show_all()
            case '2':
                classes.add_class()
            case '3':
                classes.update_class()
            case '4':
                classes.delete_class()
            case '5':
                classes.search_class()
            case '6':
                print("Thoát chương trình , cảm ơn đã sử dụng")
                break
            case _:
                print("Lựa chọn không hợp lệ , vui lòng chọn lại")

if __name__ == '__main__':
    main()