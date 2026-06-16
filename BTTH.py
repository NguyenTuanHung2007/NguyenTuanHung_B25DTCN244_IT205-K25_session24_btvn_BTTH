class Drink:
    def __init__(self, code, name, price):
        # Thuộc tính công khai (Public)
        self.code = code
        self.name = name
        # Thuộc tính riêng tư (Private) - Tính đóng gói (Encapsulation)
        self.__price = price
        # Trạng thái kinh doanh mặc định
        self.is_available = True

    # Sử dụng @property để cho phép đọc giá bán mà không được sửa trực tiếp
    @property
    def price(self):
        return self.__price

    # Phương thức thực thể để thay đổi trạng thái kinh doanh
    def toggle_available(self):
        self.is_available = not self.is_available

def show_menu(menu):
    """Chức năng 1: Xem danh sách đồ uống"""
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print(f"{'Mã món':<7} | {'Tên món':<20} | {'Giá bán':<8} | {'Trạng thái'}")
    print("-" * 55)
    
    if not menu:
        print("Thực đơn hiện đang trống")
        return

    for drink in menu:
        # Lấy giá bán thông qua property price
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        print(f"{drink.code:<7} | {drink.name:<20} | {drink.price:<8} | {status}")

def add_drink(menu):
    """Chức năng 2: Thêm đồ uống mới"""
    print("\n--- THÊM ĐỒ UỐNG MỚI ---")
    code = input("Nhập mã món: ").strip().upper()

    for drink in menu:
        if drink.code == code:
            print("Mã món đã tồn tại trong hệ thống")
            return

    name = input("Nhập tên món: ")
    try:
        price = int(input("Nhập giá bán: "))
        # Kiểm tra điều kiện giá hợp lệ
        if price <= 0:
            print("Giá bán không hợp lệ")
            return
        
        # Tạo đối tượng mới từ Class Drink và thêm vào danh sách
        new_drink = Drink(code, name, price)
        menu.append(new_drink)
        print(f"Thành công: Đã thêm món {name} vào thực đơn")
    except ValueError:
        print("Lỗi: Giá bán phải là một con số")

def update_status(menu):
    """Chức năng 3: Cập nhật trạng thái kinh doanh"""
    print("\n--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")
    code = input("Nhập mã món cần cập nhật: ").strip().upper()
    
    for drink in menu:
        if drink.code == code:
            # Gọi phương thức toggle_available của đối tượng
            drink.toggle_available()
            status = "Đang bán" if drink.is_available else "Ngừng bán"
            print(f"Đã cập nhật trạng thái món {code}. Trạng thái hiện tại: {status}")
            return
            
    print("Không tìm thấy món có mã này")

def main():
    menu = [
        Drink("CF01", "Cà phê sữa", 35000),
        Drink("TS01", "Trà sữa matcha", 45000),
        Drink("TD01", "Trà đào cam sả", 40000)
    ]

    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            show_menu(menu)
        elif choice == "2":
            add_drink(menu)
        elif choice == "3":
            update_status(menu)
        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại")

if __name__ == "__main__":
    main()