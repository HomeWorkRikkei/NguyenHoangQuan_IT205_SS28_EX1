import re
from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3_000_000

    def __init__(self, emp_code, full_name):
        if not self.validate_employee_code(emp_code):
            raise ValueError(
                "Ma nhan su khong hop le! Phai gom dung 10 ky tu va bat dau bang RKE."
            )
        self.emp_code = emp_code
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        cleaned = re.sub(r"\s+", " ", value.strip())
        self._full_name = cleaned.upper()

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_hours(self, hours):
        if hours <= 0:
            raise ValueError("So lieu cap nhat hieu suat khong duoc nho hon hoac bang 0")
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        raise NotImplementedError

    @abstractmethod
    def update_kpi(self, progress):
        raise NotImplementedError

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    def __repr__(self):
        return f"<{self.__class__.__name__} {self.emp_code} - {self.full_name}>"

    @staticmethod
    def validate_employee_code(emp_code):
        return (
            isinstance(emp_code, str)
            and len(emp_code) == 10
            and emp_code.startswith("RKE")
        )

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        if new_rate <= 0:
            raise ValueError("Muc luong co so moi phai lon hon 0")
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name, teaching_slots=0):
        super().__init__(emp_code, full_name)
        self.teaching_slots = teaching_slots
        self.kpi_score = 0

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500_000)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("So lieu cap nhat hieu suat khong duoc nho hon hoac bang 0")
        self.kpi_score = progress

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name, revenue_generated=0, kpi_target=100_000_000):
        super().__init__(emp_code, full_name)
        self.revenue_generated = revenue_generated
        self.kpi_target = kpi_target

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("So lieu cap nhat hieu suat khong duoc nho hon hoac bang 0")
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name, teaching_slots=0,
                 revenue_generated=0, kpi_target=100_000_000):
        Lecturer.__init__(self, emp_code, full_name, teaching_slots)
        AdmissionStaff.__init__(self, emp_code, full_name, revenue_generated, kpi_target)

    def calculate_salary(self):
        base = self.working_hours * self.base_salary_rate
        teaching_bonus = self.teaching_slots * 500_000
        commission = self.revenue_generated * 0.05
        return base + teaching_bonus + commission

    def update_kpi(self, progress):
        AdmissionStaff.update_kpi(self, progress)


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[He thong VCB Corporate]: Dang ket noi toi cong chi tra Rikkei...")
        print("Xac thuc doi tac bang Duck Typing thanh cong!")
        print(
            f"Ngan hang doi tac da giai ngan thanh cong so tien: "
            f"{amount:,.0f} VND toi nhan su {employee.emp_code}."
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[He thong Techcombank Corporate]: Dang ket noi toi cong chi tra Rikkei...")
        print("Xac thuc doi tac bang Duck Typing thanh cong!")
        print(
            f"Ngan hang doi tac da giai ngan thanh cong so tien: "
            f"{amount:,.0f} VND toi nhan su {employee.emp_code}."
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print(
            "Cong dich vu ngan hang doanh nghiep khong hop le hoac chua duoc "
            "lien ket lien thong ky thuat."
        )


employees = []
current_employee = None


def print_header():
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyen dung nhan su moi (Chon loai hop dong nhan su)")
    print("2. Xem thong tin & Kiem tra thu tu ke thua (MRO)")
    print("3. Ghi nhan cong nhat & Cap nhat KPI (Tinh da hinh)")
    print("4. Tong hop quy luong va ngan sach chi tra")
    print("5. Kiem tra gop gio lam viec & So sanh hieu suat (Overloading)")
    print("6. Giai ngan luong qua Cong thanh toan doi tac (Duck Typing)")
    print("7. Thoat chuong trinh")
    print("==============================================")


def read_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Du lieu nhap khong hop le (phai la so).")
        return None


def menu_recruit():
    print("\n--- CHON LOAI NHAN SU KHOI TAO ---")
    print("1. Lecturer (Giang vien chuyen trach)")
    print("2. Admission Staff (Nhan vien Tuyen sinh)")
    print("3. Hybrid Manager (Quan ly kiem Giang day)")
    choice = input("Chon loai nhan su (1-3): ").strip()

    emp_code = input("Nhap ma nhan su 10 ky tu: ").strip()
    if not BaseEmployee.validate_employee_code(emp_code):
        print("Ma nhan su khong hop le! Phai gom dung 10 ky tu va bat dau bang RKE.")
        return

    full_name = input("Nhap ho va ten: ")

    global current_employee
    try:
        if choice == "1":
            new_emp = Lecturer(emp_code, full_name)
            print(f"Tuyen dung Giang vien thanh cong!\nTen nhan su: {new_emp.full_name}")
        elif choice == "2":
            new_emp = AdmissionStaff(emp_code, full_name)
            print(f"Tuyen dung Nhan vien Tuyen sinh thanh cong!\nTen nhan su: {new_emp.full_name}")
        elif choice == "3":
            new_emp = HybridManager(emp_code, full_name)
            print(f"Tuyen dung Hybrid Manager thanh cong!\nTen nhan su: {new_emp.full_name}")
        else:
            print("Lua chon khong hop le.")
            return
    except ValueError as e:
        print(f"Ma nhan su khong hop le! {e}")
        return

    employees.append(new_emp)
    current_employee = new_emp


def menu_view_info():
    if current_employee is None:
        print("Chua co nhan su nao duoc chon. Vui long tuyen dung hoac chon nhan su truoc.")
        return

    emp = current_employee
    print("\n--- THONG TIN NHAN SU HIEN TAI ---")
    print(f"Loai nhan su: {type(emp).__name__}")
    print(f"To chuc: {emp.company_name}")
    print(f"Ma nhan su: {emp.emp_code}")
    print(f"Ho va ten: {emp.full_name}")
    print(f"So gio lam viec: {emp.working_hours} gio")

    if isinstance(emp, Lecturer):
        print(f"So ca da day: {emp.teaching_slots} ca")
    if isinstance(emp, AdmissionStaff):
        print(f"Doanh so mang ve: {emp.revenue_generated:,.0f} VND")

    print("\n--- THU TU KE THUA (MRO) ---")
    mro_names = [klass.__name__ for klass in type(emp).__mro__]
    print(" -> ".join(mro_names))


def menu_update_performance():
    if current_employee is None:
        print("Chua co nhan su nao duoc chon.")
        return

    emp = current_employee
    print("\n--- GHI NHAN CONG NHAT & HIEU SUAT ---")
    print("1. Ghi nhan tham gia dung lop (Chi danh cho Giang vien/Hybrid)")
    print("2. Cap nhat tien do KPI / Doanh so")
    task = input("Chon tac vu (1-2): ").strip()

    if task == "1":
        if not isinstance(emp, Lecturer):
            print("Chuc nang nay chi danh cho Giang vien/Hybrid Manager.")
            return
        emp.conduct_class()
        print(
            f"Ghi nhan thanh cong! Thay/Co da hoan thanh them 1 ca day.\n"
            f"So ca day hien tai: {emp.teaching_slots} ca.\n"
            f"So gio lam viec tich luy: {emp.working_hours} gio."
        )
    elif task == "2":
        value_str = input("Nhap gia tri tien do KPI / doanh so hop dong moi mang ve: ").strip()
        try:
            value = float(value_str)
            emp.update_kpi(value)
            print("\nCap nhat KPI thanh cong!")
            if isinstance(emp, AdmissionStaff):
                print(f"Doanh so tich luy moi: {emp.revenue_generated:,.0f} VND.")
            elif isinstance(emp, Lecturer):
                print(f"Diem KPI giang day moi: {emp.kpi_score}.")
        except ValueError as e:
            print(f"Loi du lieu: {e}")
    else:
        print("Lua chon khong hop le.")


def menu_calculate_salary():
    if current_employee is None:
        print("Chua co nhan su nao duoc chon.")
        return

    emp = current_employee
    total_salary = emp.calculate_salary()
    hourly_pay = emp.working_hours * emp.base_salary_rate
    extra = total_salary - hourly_pay

    print("\n--- CHI TIET QUY LUONG NHAN SU ---")
    print(f"Nhan su: {emp.full_name} (Loai: {type(emp).__name__})")
    print(f"Muc luong co so he thong: {emp.base_salary_rate:,.0f} VND")
    print(f"So gio lam viec tich luy: {emp.working_hours} gio")
    print(f"Luong cung tinh theo gio: {hourly_pay:,.0f} VND")

    if isinstance(emp, HybridManager):
        print(f"Phu cap ca day + Hoa hong tuyen sinh tich hop: {extra:,.0f} VND")
    elif isinstance(emp, Lecturer):
        print(f"Phu cap ca day: {extra:,.0f} VND")
    elif isinstance(emp, AdmissionStaff):
        print(f"Hoa hong tuyen sinh: {extra:,.0f} VND")

    print(f"Tong luong thuc nhan thang nay: {total_salary:,.0f} VND")


def menu_compare_hours():
    if current_employee is None:
        print("Chua co nhan su nao duoc chon.")
        return

    others = [e for e in employees if e is not current_employee]
    if not others:
        print("Chua co nhan su khac trong he thong de doi ung so sanh.")
        return

    print("\n--- DONG BO & SO SANH GIO CONG (OPERATOR OVERLOADING) ---")
    print(f"Nhan su hien tai (A): {current_employee.full_name} (Gio cong: {current_employee.working_hours} gio)")
    print("Danh sach nhan su doi ung kha dung:")
    for idx, e in enumerate(others, start=1):
        print(f"{idx}. {e.emp_code} ({e.full_name} - Gio cong: {e.working_hours} gio)")

    idx = read_int("Chon nhan su doi ung (B) theo so thu tu: ")
    if idx is None or idx < 1 or idx > len(others):
        print("Lua chon khong hop le.")
        return

    other = others[idx - 1]

    if current_employee < other:
        print(f"[Ket qua So sanh (__lt__)]: Gio cong cong hien cua nhan su A IT HON nhan su B.")
    elif other < current_employee:
        print(f"[Ket qua So sanh (__lt__)]: Gio cong cong hien cua nhan su A NHIEU HON nhan su B.")
    else:
        print(f"[Ket qua So sanh (__lt__)]: Gio cong cong hien cua 2 nhan su BANG NHAU.")

    total_hours = current_employee + other
    print(f"[Ket qua Tong hop (__add__)]: Tong so gio lam viec cua ca 2 nhan su la: {total_hours} gio.")


def menu_disburse_payroll():
    if current_employee is None:
        print("Chua co nhan su nao duoc chon.")
        return

    print("\n--- CHI TRA LUONG QUA CONG DOI TAC TRUNG GIAN ---")
    print("1. Chi tra qua tai khoan Doanh nghiep Vietcombank")
    print("2. Chi tra qua tai khoan Doanh nghiep Techcombank")
    choice = input("Chon cong ngan hang (1-2): ").strip()

    amount_str = input("Nhap so tien giai ngan: ").strip()
    try:
        amount = float(amount_str)
    except ValueError:
        print("So tien khong hop le.")
        return

    if choice == "1":
        service = VietcombankCorporateService()
    elif choice == "2":
        service = TechcombankCorporateService()
    else:
        print("Lua chon khong hop le.")
        return

    execute_payroll(service, current_employee, amount)


def main():
    global current_employee
    while True:
        print_header()
        choice = input("Chon chuc nang (1-7): ").strip()

        if choice == "1":
            menu_recruit()
        elif choice == "2":
            menu_view_info()
        elif choice == "3":
            menu_update_performance()
        elif choice == "4":
            menu_calculate_salary()
        elif choice == "5":
            menu_compare_hours()
        elif choice == "6":
            menu_disburse_payroll()
        elif choice == "7":
            print("Cam on da su dung he thong Quan ly Nhan su Rikkei Education Pro!")
            break
        else:
            print("Lua chon khong hop le, vui long chon tu 1-7.")


if __name__ == "__main__":
    main()