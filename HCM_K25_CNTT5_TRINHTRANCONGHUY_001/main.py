import os
import re

employees = []

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def invalid_choice():
    print("Lua chon khong hop le!")

def is_valid_ma_nv(ma_nv):
    return bool(re.match(r'^[A-Z0-9]{3,10}$', ma_nv))

def is_valid_ho_ten(ho_ten):
    return bool(re.match(r'^[A-Za-zÀ-ỹ\s]+$', ho_ten.strip())) and len(ho_ten.strip()) >= 3

def ma_nv_exists(ma_nv):
    return any(emp['ma_nv'] == ma_nv for emp in employees)

def main_menu():
    actions = {
        "1": display_employees,
        "2": add_employee,
        "3": update_employee,
        "4": delete_employee,
        "5": search_employee,
        "6": payroll_summary,
        "7": classify_all_employees,
        "8": lambda: print("\nTam biet!"),
    }

    while True:
        clear_screen()
        print("   QUAN LY NHAN SU & TINH LUONG")
        print("-"*55)
        print("1. Hien thi danh sach nhan vien")
        print("2. Them nhan vien moi")
        print("3. Cap nhat thong tin")
        print("4. Xoa nhan vien")
        print("5. Tim kiem nhan vien")
        print("6. Thong ke quy luong")
        print("7. Phan loai thu nhap")
        print("8. Thoat")
        
        choice = input("Chon chuc nang (1-8): ").strip()
        if choice in actions:
            actions[choice]()
        else:
            invalid_choice()
        
        if choice == "8":
            break
        input("\nNhan Enter de tiep tuc...")


def display_employees():
    if not employees:
        print("Danh sach hien dang trong!")
        return
    print(f"{'STT':<3} {'Ma NV':<8} {'Ho ten':<25} {'Luong ngay':<12} {'Ngay cong':<10} {'Phu cap':<12} {'Tong':<12} {'Loai'}")
    print("-" * 95)
    for i, emp in enumerate(employees, 1):
        total = emp['luong_ngay'] * emp['ngay_cong'] + emp['phu_cap']
        print(f"{i:<3} {emp['ma_nv']:<8} {emp['ho_ten']:<25} {emp['luong_ngay']:<12,} {emp['ngay_cong']:<10} {emp['phu_cap']:<12,} {total:<12,} {classify_income(total)}")


def add_employee():
    print("\n--- Them nhan vien ---")
    
    # Validate Mã NV
    ma_nv = input("Ma nhan vien: ").strip().upper()
    if not ma_nv:
        print("Ma nhan vien khong duoc trong!")
        return
    if not is_valid_ma_nv(ma_nv):
        print("Ma nhan vien chi duoc chua chu hoa va so, do dai 3-10 ky tu!")
        return
    if ma_nv_exists(ma_nv):
        print("Ma nhan vien da ton tai!")
        return

    # Validate Họ tên
    ho_ten = input("Ho va ten: ").strip()
    if not ho_ten:
        print("Ho ten khong duoc trong!")
        return
    if not is_valid_ho_ten(ho_ten):
        print("Ho ten chi duoc chua chu cai va khoang trang, toi thieu 3 ky tu!")
        return

    try:
        luong_ngay = int(input("Luong ngay (VND): "))
        ngay_cong = int(input("So ngay cong: "))
        phu_cap = int(input("Phu cap (VND): "))

        if luong_ngay <= 0:
            print("Luong ngay phai lon hon 0!")
            return
        if not (0 <= ngay_cong <= 31):
            print("So ngay cong phai nam trong khoang 0 - 31!")
            return
        if phu_cap < 0:
            print("Phu cap khong duoc am!")
            return
        if luong_ngay > 10000000 or phu_cap > 5000000:
            print("Gia tri qua lon! Vui long kiem tra lai.")
            return
    except ValueError:
        print("Vui long nhap so nguyen hop le!")
        return

    employees.append({
        "ma_nv": ma_nv,
        "ho_ten": ho_ten,
        "luong_ngay": luong_ngay,
        "ngay_cong": ngay_cong,
        "phu_cap": phu_cap
    })
    print("Them nhan vien thanh cong!")


def update_employee():
    ma = input("Ma nhan vien can sua: ").strip().upper()
    for emp in employees:
        if emp['ma_nv'] == ma:
            print(f"Dang cap nhat: {emp['ho_ten']}")
            try:
                # Luong ngay
                x = input(f"Luong ngay ({emp['luong_ngay']}): ").strip()
                if x:
                    luong = int(x)
                    if luong <= 0:
                        print("Luong ngay phai lon hon 0!")
                        return
                    if luong > 10000000:
                        print("Luong ngay qua lon!")
                        return
                    emp['luong_ngay'] = luong

                # Ngay cong
                x = input(f"Ngay cong ({emp['ngay_cong']}): ").strip()
                if x:
                    ngay = int(x)
                    if not (0 <= ngay <= 31):
                        print("So ngay cong phai tu 0 den 31!")
                        return
                    emp['ngay_cong'] = ngay

                # Phu cap
                x = input(f"Phu cap ({emp['phu_cap']}): ").strip()
                if x:
                    phu = int(x)
                    if phu < 0:
                        print("Phu cap khong duoc am!")
                        return
                    if phu > 5000000:
                        print("Phu cap qua lon!")
                        return
                    emp['phu_cap'] = phu

                print("Cap nhat thong tin thanh cong!")
            except ValueError:
                print("Nhap sai dinh dang so!")
            return
    print("Khong tim thay nhan vien!")


def delete_employee():
    ma = input("Ma nhan vien can xoa: ").strip().upper()
    if not ma:
        print("Ma nhan vien khong duoc de trong!")
        return
    for i, emp in enumerate(employees):
        if emp['ma_nv'] == ma:
            confirm = input(f"Ban co chac chan muon xoa {emp['ho_ten']} ? (y/n): ").lower().strip()
            if confirm == 'y':
                employees.pop(i)
                print("Da xoa nhan vien thanh cong!")
            else:
                print("Da huy thao tac xoa.")
            return
    print("Khong tim thay nhan vien!")


def search_employee():
    key = input("Nhap ma hoac ten de tim kiem: ").strip().lower()
    if not key:
        print("Tu khoa tim kiem khong duoc de trong!")
        return
    found = False
    print("\nKet qua tim kiem:")
    for emp in employees:
        if key in emp['ma_nv'].lower() or key in emp['ho_ten'].lower():
            total = emp['luong_ngay'] * emp['ngay_cong'] + emp['phu_cap']
            print(f"{emp['ma_nv']} - {emp['ho_ten']} | Tong: {total:,} | Loai: {classify_income(total)}")
            found = True
    if not found:
        print("Khong tim thay nhan vien nao!")


def payroll_summary():
    if not employees:
        print("Chua co du lieu nhan vien!")
        return
    total = sum(e['luong_ngay'] * e['ngay_cong'] + e['phu_cap'] for e in employees)
    print(f"Tong quy luong: {total:,} VND")
    print(f"So nhan vien: {len(employees)}")


def classify_all_employees():
    if not employees:
        print("Chua co nhan vien!")
        return
    print("Ma NV    Ho ten                  Tong thu nhap   Loai")
    print("-" * 65)
    for emp in employees:
        t = emp['luong_ngay'] * emp['ngay_cong'] + emp['phu_cap']
        print(f"{emp['ma_nv']:<8} {emp['ho_ten']:<25} {t:<15,} {classify_income(t)}")


def classify_income(total):
    if total < 9000000:
        return "Thap"
    elif total < 15000000:
        return "Trung binh"
    elif total < 30000000:
        return "Kha"
    else:
        return "Cao"


if __name__ == "__main__":
    print("Chuong trinh da khoi dong...")
    main_menu()