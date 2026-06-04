#phân tích
#tại vì .strip() và title() chỉ là một phương thức chuyển hóa dữ liệu chỉ thay đổi giao diện của chuỗi chứ không tác động đến chuỗi gốc,đồng thời trong string có tính chất bất biến
#ta cần sửa lại extend thay vì là extend thì ta thêm append
#phương thức extend sẽ tách từng ký tự ra rồi thêm vào list chứ ko gộp vào như append 
# để khắc phục ta cần thay đổi phương thức extend bằng append
# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  ".strip().title()

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)