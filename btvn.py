import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def show_devices(devices):
    if not devices:
        print("\n--- HỆ THỐNG TRỐNG (KHÔNG CÓ THIẾT BỊ) ---")
        return

    print("\n" + "="*80)
    print(f"{'Mã TB':<10}{'Vị trí xưởng':<25}{'Chỉ số cũ':<12}{'Chỉ số mới':<12}{'Trạng thái':<15}")
    print("="*80)
    for dev in devices:
        print(f"{dev['id']:<10}{dev['location']:<25}{dev['old_index']:<12}{dev['new_index']:<12}{dev['status']:<15}")
    print("="*80)

def update_indices(devices):
    print("\n--- CẬP NHẬT CHỈ SỐ ĐIỆN ---")
    device_id = input("Nhập mã thiết bị: ").strip()
    
    target_device = None
    for dev in devices:
        if dev['id'] == device_id:
            target_device = dev
            break
            
    if not target_device:
        print(f"Lỗi [ERR-E01]: Không tìm thấy mã thiết bị '{device_id}' trong hệ thống!")
        return

    while True:
        try:
            old_idx = float(input(f"Nhập chỉ số cũ hiện tại ({target_device['old_index']}): "))
            if old_idx < 0:
                print("Lỗi: Chỉ số cũ phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập vào một số hợp lệ!")

    while True:
        try:
            new_idx = float(input("Nhập chỉ số mới: "))
            if new_idx < 0:
                print("Lỗi: Chỉ số mới phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")
                continue
            if new_idx < old_idx:
                print("Lỗi [ERR-E02]: Chỉ số mới không được nhỏ hơn chỉ số cũ! Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập vào một số hợp lệ!")

    target_device['old_index'] = old_idx
    target_device['new_index'] = new_idx
    print(f"Cập nhật thành công cho thiết bị {device_id}!")

def activate_warning(devices):
    print("\n--- KÍCH HOẠT CẢNH BÁO QUÁ TẢI ---")
    device_id = input("Nhập mã thiết bị cần duyệt cảnh báo: ").strip()
    
    target_device = None
    for dev in devices:
        if dev['id'] == device_id:
            target_device = dev
            break
            
    if not target_device:
        print(f"Lỗi [ERR-E01]: Không tìm thấy mã thiết bị '{device_id}'!")
        return

    if target_device['status'] == 'Overload':
        print(f"Lỗi [ERR-E04]: Thiết bị {device_id} đã ở trạng thái Overload từ trước!")
        return

    consumption = target_device['new_index'] - target_device['old_index']
    if consumption > 5000:
        target_device['status'] = 'Overload'
        logging.warning(f"Thiết bị {device_id} tại {target_device['location']} vượt ngưỡng an toàn ({consumption} kWh). Trạng thái chuyển sang OVERLOAD!")
        print(f"Kích hoạt trạng thái Overload thành công cho thiết bị {device_id}!")
    else:
        print(f"Thiết bị {device_id} hoạt động bình thường (Tiêu thụ: {consumption} kWh <= 5000 kWh).")

def calculate_energy_financials(devices):
    total_consumption = 0
    for dev in devices:
        total_consumption += (dev['new_index'] - dev['old_index'])
        
    base_price = 3000
    total_money_before = total_consumption * base_price
    
    if total_consumption >= 50000:
        discount_percent = 3
    else:
        discount_percent = 0
        
    discount_amount = total_money_before * (discount_percent / 100)
    total_money_after = total_money_before - discount_amount
    
    return (total_consumption, discount_percent, total_money_after)

def main():
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]
    
    while True:
        print("\n" + "="*15 + " SMART ENERGY MONITOR MENU " + "="*15)
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        print("="*57)
        
        try:
            choice = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Lỗi: Vui lòng nhập số từ 1 đến 5, không nhập ký tự chữ!")
            continue
            
        if choice == 1:
            show_devices(devices)
        elif choice == 2:
            update_indices(devices)
        elif choice == 3:
            activate_warning(devices)
        elif choice == 4:
            total_energy, discount, total_cost = calculate_energy_financials(devices)
            print("\n" + "-"*40)
            print(f"Tổng lượng điện tiêu thụ toàn nhà máy: {total_energy:,.1f} kWh")
            print(f"Phần trăm chiết khấu áp dụng: {discount}%")
            print(f"Tổng tiền điện sau chiết khấu: {total_cost:,.0f} VND")
            print("-"*40)
        elif choice == 5:
            print("\nCảm ơn bạn đã sử dụng hệ thống Smart Energy Monitor. Tạm biệt!")
            break
        else:
            print("Lỗi: Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 5.")

if __name__ == '__main__':
    main()