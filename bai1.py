# Phân tích lỗi
# Ví dụ : 
# Dữ liệu nhập vào: 
# Họ tên: Nguyễn Văn A
# Tuổi: 25
# Triệu chứng: Đau đầu
# Kết quả in ra phiếu: 
# Họ tên bệnh nhân: Đau đầu
# Tuổi: Nguyễn Văn A
# Triệu chứng: 25
# nhưng phần print() in sai biến nên kết quả bị nhầm dữ liệu
# vì sao chương trình không bị crash: chương trình không có lỗi cú pháp, các bién hợp lệ
# nguyên nhân lỗi: gán đúng dữ liệu khi nhập nhưng in sai biến ở phần output
# cụ thể là print("Tên bệnh nhân: ", symptom) - mà in nhầm triệu chứng



# Sửa code 
print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ')
name_patient = input ('Nhập tên bệnh nhân: ')
age = int(input ('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bênh: ')

print(' -- PHIẾU KHÁM BỆNH --- ')
print ('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print ('Triệu chứng:', symptom) 