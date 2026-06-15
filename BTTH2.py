saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50_000_000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120_000_000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]
 
EARLY_WITHDRAWAL_RATE = 0.5  # Lãi suất cố định khi rút trước hạn

while True:

    print("  HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK")
    print("  1. Xem danh sách sổ tiết kiệm")
    print("  2. Mở sổ tiết kiệm mới")
    print("  3. Cập nhật thông tin sổ tiết kiệm")
    print("  4. Tất toán hoặc xóa sổ tiết kiệm")
    print("  5. Tính lãi dự kiến khi đến hạn")
    print("  6. Kiểm tra điều kiện rút trước hạn")
    print("  7. Thoát chương trình")
 
    choice = input("Nhập lựa chọn của bạn (1-7): ").strip()
 
    match choice:
 
        case "1":
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("\nDanh sách sổ tiết kiệm:")
                for index, account in enumerate(saving_accounts, start=1):
                    print(
                        f"{index}. "
                        f"Mã sổ: {account['account_id']} | "
                        f"Khách hàng: {account['customer_name']} | "
                        f"Số tiền gửi: {account['balance']} | "
                        f"Kỳ hạn: {account['term_months']} tháng | "
                        f"Lãi suất: {account['interest_rate']}%/năm | "
                        f"Trạng thái: {account['status']}"
                    )
 

        case "2":
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
 
            account_exists = False
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    account_exists = True
                    break
 
            if account_exists:
                print("Mã sổ tiết kiệm đã tồn tại!")
 
            else:
                customer_name = input("Nhập tên khách hàng: ").strip()
 
                if not customer_name:
                    print("Tên khách hàng không được để trống")
 
                else:
                    balance_str = input("Nhập số tiền gửi: ").strip()
                    balance_valid = balance_str.isdigit() and int(balance_str) > 0
 
                    if not balance_valid:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
 
                    else:
                        term_str = input("Nhập kỳ hạn gửi theo tháng: ").strip()
                        term_valid = term_str.isdigit() and int(term_str) > 0
 
                        if not term_valid:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
 
                        else:
                            rate_str = input("Nhập lãi suất năm: ").strip()
                            rate_valid = rate_str.replace(".", "", 1).isdigit() and float(rate_str) > 0
 
                            if not rate_valid:
                                print("Lãi suất không hợp lệ!")
 
                            else:
                                new_account = {
                                    "account_id": account_id,
                                    "customer_name": customer_name,
                                    "balance": int(balance_str),
                                    "term_months": int(term_str),
                                    "interest_rate": float(rate_str),
                                    "status": "active"
                                }
                                saving_accounts.append(new_account)
                                print(f"Đã mở sổ tiết kiệm mới thành công! Mã sổ: {account_id}")
 
        case "3":
            account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
 

            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found_account = acc
                    break
 
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
 
            elif found_account["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
 
            else:
                customer_name = input("Nhập tên khách hàng mới: ").strip()
 
                if not customer_name:
                    print("Tên khách hàng không được để trống")
 
                else:
                    balance_str = input("Nhập số tiền gửi mới: ").strip()
                    balance_valid = balance_str.isdigit() and int(balance_str) > 0
 
                    if not balance_valid:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
 
                    else:
                        term_str = input("Nhập kỳ hạn mới theo tháng: ").strip()
                        term_valid = term_str.isdigit() and int(term_str) > 0
 
                        if not term_valid:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
 
                        else:

                            rate_str = input("Nhập lãi suất năm mới: ").strip()
                            rate_valid = rate_str.replace(".", "", 1).isdigit() and float(rate_str) > 0
 
                            if not rate_valid:
                                print("Lãi suất không hợp lệ!")
 
                            else:
                                found_account["customer_name"] = customer_name
                                found_account["balance"]       = int(balance_str)
                                found_account["term_months"]   = int(term_str)
                                found_account["interest_rate"] = float(rate_str)
                                print(f"Đã cập nhật thông tin sổ {account_id} thành công!")
 
        case "4":
            account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
 
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found_account = acc
                    break
 
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
 
            elif found_account["status"] == "closed":
                print("Sổ tiết kiệm này đã được tất toán trước đó!")
 
            else:
                # Đổi trạng thái → "closed", giữ lại để đối soát lịch sử
                found_account["status"] = "closed"
                print(f"Đã tất toán sổ tiết kiệm {account_id} thành công!")
 
        case "5":
            account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
 
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found_account = acc
                    break
 
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
 
            elif found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
 
            else:
                balance       = found_account["balance"]
                interest_rate = found_account["interest_rate"]
                term_months   = found_account["term_months"]
 
                interest = balance * interest_rate / 100 * term_months / 12
                total    = balance + interest
 
                print(f"\n--- Thông tin lãi dự kiến sổ {account_id} ---")
                print(f"  Số tiền gửi          : {balance:,.0f} VNĐ")
                print(f"  Lãi suất             : {interest_rate}%/năm")
                print(f"  Kỳ hạn               : {term_months} tháng")
                print(f"  Tiền lãi dự kiến     : {interest:,.0f} VNĐ")
                print(f"  Tổng tiền khi đáo hạn: {total:,.0f} VNĐ")

        case "6":
            account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
 
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found_account = acc
                    break
 
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
 
            elif found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
 
            else:
                actual_months_str = input("Nhập số tháng thực gửi: ").strip()
                actual_months_valid = actual_months_str.isdigit() and int(actual_months_str) > 0
 
                if not actual_months_valid:
                    print("Số tháng thực gửi không hợp lệ!")
 
                else:
                    actual_months = int(actual_months_str)
                    balance       = found_account["balance"]
                    term_months   = found_account["term_months"]
                    original_rate = found_account["interest_rate"]
 
                    if actual_months < term_months:
                        withdrawal_type = "RÚT TRƯỚC HẠN"
                        applied_rate    = EARLY_WITHDRAWAL_RATE
                        note = f"(Lãi suất phạt: {EARLY_WITHDRAWAL_RATE}%/năm thay vì {original_rate}%/năm)"
                    else:
                        withdrawal_type = "ĐỦ KỲ HẠN"
                        applied_rate    = original_rate
                        note = "(Hưởng lãi suất gốc theo hợp đồng)"
 
                    actual_interest = balance * applied_rate / 100 * actual_months / 12
                    total           = balance + actual_interest
 
                    print(f"\n--- Kết quả kiểm tra rút tiền sổ {account_id} ---")
                    print(f"  Tình trạng           : {withdrawal_type}")
                    print(f"  Số tháng thực gửi    : {actual_months} tháng / {term_months} tháng kỳ hạn")
                    print(f"  Lãi suất áp dụng     : {applied_rate}%/năm  {note}")
                    print(f"  Tiền lãi thực nhận   : {actual_interest:,.0f} VNĐ")
                    print(f"  Tổng tiền thực nhận  : {total:,.0f} VNĐ")

        case "7":
            print("Cảm ơn bạn đã sử dụng hệ thống TechBank. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")
 