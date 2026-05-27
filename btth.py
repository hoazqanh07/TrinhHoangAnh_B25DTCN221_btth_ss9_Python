branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] #(Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False] #(True là Đạt chỉ tiêu, False là Không đạt)

while True: 
    print("""
            ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
            1. Hiển thị báo cáo doanh thu tổng hợp
            2. Thống kê chi nhánh Cao nhất / Thấp nhất
            3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
            4. Thoát chương trình
            ================================================
          """)
    
    choice = int(input("\n Mời bạn nhập lựa chọn từ 1- 4: "))
    
    match choice:
        case 1: 
            print("\n =================== BÁO CÁO DOANH THU TỔNG HỢP ===================")
            total = 0
            
            for i in range(len(branch_names)):
                status = "Đạt" if target_achieved[i] else "Không đạt"
                print(f"Tên cơ sở: {branch_names[i]} | Doanh Thu: {daily_revenues[i]} | Trạng thái: {target_achieved[i]}")
                total += daily_revenues[i]
            print("====================================================================")    
            print(f"\n TỔNG DOANH THU TOÀN VÙNG LÀ: {total} VND.")
            
        case 2: 
            print("\n ==================== THỐNG KÊ CƠ SỞ NỔI BẬT ====================")
            
            max_revenues = max(daily_revenues)
            min_revenues = min(daily_revenues)
            
            for i in range(len(daily_revenues)):
                if  daily_revenues[i] == max_revenues:
                    print(f"Cơ sở có doanh thu cao nhất là: {branch_names[i]} | Doanh thu là: {daily_revenues[i]} VND.")
                    
                if  daily_revenues[i] == min_revenues:
                    print(f"Cơ sở có doanh thu thấp nhất là: {branch_names[i]} | Doanh thu là: {daily_revenues[i]} VND.")
                    
        case 3: 
            print("\n =============== DANH SÁCH CƠ SỞ CẦN ĐƯỢC HỖ TRỢ TRA CỨU ==============")
            false_branches = []
            
            for i in range (len(target_achieved)):
                if target_achieved[i] == False:
                    false_branches.append(branch_names[i])
            print(false_branches)
                    
        case 4:
            print("Kết thúc chương trình!")
            break
        case _: 
            print("Lựa chọn không hợp lệ vui lòng chọn lại!")