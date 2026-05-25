raw_input = '   nGuen vaN aN  ;  2024   '
while True:
    choice = int(input('''
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
Nhập lựa chọn của bạn (1-4): '''))
    match choice:
        case 1:
            print(f'Chuỗi dữ liệu gôc hiện tại: \n{raw_input}')
        case 2:
            input_list = raw_input.split(';')
            full_name = input_list[0]
            full_name = input_list.strip()
            full_name = input_list.title()
            birth_year = input_list[1]
            age = 2026 - birth_year
            print(f'''
[KÊT QUẢ CHUẨN HÓA DỮ LIỆU]:
- Họ và tên: {full_name}
- Tuổi hiện tại: {age} tuổi''')
        case 3:
            input_list = raw_input.split(';')
            full_name = input_list[0].strip().title()
            birth_year = input_list[1]
            name = full_name.splist()
            name1 = full_name[0]
            name2 = full_name[1]
            name3 = full_name[2]
            email = (name1[0] + name2[0] + name3).lower()
            id = name3.upper() + birth_year[-2:]
            print(f'''
THẺ THÀNH VIÊN MỚI
Họ và tên: {full_name}
Mã ID: {id}
Email: {email}@company.com''')
        case 4:
            print('Chương trình đã dừng!')
            break
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại!')