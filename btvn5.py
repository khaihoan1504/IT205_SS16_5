def find_patient_index(patients, er_id):
    for i, p in enumerate(patients):
        if p.split("|")[0].upper() == er_id.upper().strip():
            return i
    return -1

def extract_vital_value(vital_string):
    return float(vital_string.split(":")[1])

def is_valid_number(val_str):
    cleaned = val_str.replace(".", "", 1)
    return cleaned.isdigit() and float(val_str) > 0

def display_dashboard(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return
    print("--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")
    for i, p in enumerate(patients, 1):
        parts = p.split("|")
        er_id = parts[0]
        name = parts[1]
        hr = parts[2].split(":")[1]
        temp = parts[3].split(":")[1]
        print(f"{i}. [{er_id}] {name:<15} | Nhịp tim: {hr} bpm | Nhiệt độ: {temp} °C")
    print("-----------------------------------------------------------------")

def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    er_id = input("Nhập mã ER: ").strip().upper()
    if not er_id:
        print("Mã ER không được để trống!")
        return
    if find_patient_index(patients, er_id) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return
        
    name = input("Nhập tên bệnh nhân: ").strip().title()
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return
        
    hr_str = input("Nhập nhịp tim HR: ").strip()
    while not is_valid_number(hr_str):
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
        hr_str = input("Nhập nhịp tim HR: ").strip()
        
    temp_str = input("Nhập nhiệt độ TEMP: ").strip()
    while not (is_valid_number(temp_str) and float(temp_str) >= 36.5):
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
        temp_str = input("Nhập nhiệt độ TEMP: ").strip()
        
    new_patient = f"{er_id}|{name}|HR:{hr_str}|TEMP:{temp_str}"
    patients.append(new_patient)
    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new_patient)

def update_vitals(patients):
    print("--- CẬP NHẬT LẠI SINH HIỆU ---")
    er_id = input("Nhập mã ER cần cập nhật: ").strip()
    idx = find_patient_index(patients, er_id)
    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
        
    parts = patients[idx].split("|")
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Sinh hiệu hiện tại: {parts[2]} | {parts[3]}")
    print("Bạn muốn cập nhật:\n1. Nhịp tim HR\n2. Nhiệt độ TEMP")
    choice = input("Chọn loại sinh hiệu: ").strip()
    
    if choice == "1":
        new_hr = input("Nhập nhịp tim mới: ").strip()
        while not is_valid_number(new_hr):
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            new_hr = input("Nhập nhịp tim mới: ").strip()
        parts[2] = f"HR:{new_hr}"
        patients[idx] = "|".join(parts)
        print("\nCập nhật nhịp tim thành công!")
    elif choice == "2":
        new_temp = input("Nhập nhiệt độ mới: ").strip()
        while not (is_valid_number(new_temp) and float(new_temp) >= 36.5):
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            new_temp = input("Nhập nhiệt độ mới: ").strip()
        parts[3] = f"TEMP:{new_temp}"
        patients[idx] = "|".join(parts)
        print("\nCập nhật nhiệt độ thành công!")
    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")

def trigger_red_alert(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return
    critical_patients = []
    for p in patients:
        parts = p.split("|")
        hr_val = extract_vital_value(parts[2])
        temp_val = extract_vital_value(parts[3])
        if hr_val > 100 or temp_val >= 39.0:
            critical_patients.append(parts)
            
    if not critical_patients:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return
        
    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
    for i, parts in enumerate(critical_patients, 1):
        er_id = parts[0]
        name = parts[1]
        hr = parts[2].split(":")[1]
        temp = parts[3].split(":")[1]
        print(f"{i}. [{er_id}] {name:<15} | HR: {hr} bpm | TEMP: {temp} °C | CẦN XỬ LÝ KHẨN CẤP")
    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(critical_patients)}")

def discharge_patient(patients):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")
    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip()
    if not er_id:
        print("Mã ER không được để trống!")
        return
    idx = find_patient_index(patients, er_id)
    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
    removed_patient = patients.pop(idx)
    name = removed_patient.split("|")[1]
    print(f"Đã chuyển khoa thành công cho bệnh nhân {name}!")

def main():
    er_patients = [
        "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
        "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
        "ER03|Le Van Cuong|HR:130|TEMP:38.2"
    ]
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")
        print("=================================================")
        choice = input("Chọn chức năng (1-6): ").strip()
        print()
        if choice == "1":
            display_dashboard(er_patients)
        elif choice == "2":
            admit_patient(er_patients)
        elif choice == "3":
            update_vitals(er_patients)
        elif choice == "4":
            trigger_red_alert(er_patients)
        elif choice == "5":
            discharge_patient(er_patients)
        elif choice == "6":
            print("Kết thúc ca trực.")
            break

if __name__ == "__main__":
    main()