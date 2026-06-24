class Order:
    def __init__(self, id, customer_name, product_name, unit_price, quantity, shipping_fee, voucher):
        self.id = id
        self.customer_name = customer_name
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.shipping_fee = shipping_fee
        self.voucher = voucher
        self.total_amount = 0
        self.order_type = "chưa phân loại"

    def calculate_total_amount(self):
        self.total_amount = self.unit_price * self.quantity + self.shipping_fee - self.voucher
    
    def classify_order(self):
        if self.total_amount >= 10000000:
            self.order_type = "VIP"
        elif self.total_amount >= 2000000:
            self.order_type = "Lớn"
        elif self.total_amount >= 500000:
            self.order_type = "Trung bình"
        else:
            self.order_type = "Nhỏ"

class OrderManager:
    def __init__(self):
        self.orders : list[Order]= []

    def show_all(self, flag = None):
        if not self.orders:
            print("danh sách rỗng!!")
            return
        if flag is None:
            flag = self.orders
        print(f"{'Mã đơn hàng':<12}| {'Tên khách hàng':<20}| {'Tên sản phẩm':<30}| {'Đơn giá':<15}| {'Số lượng':<10}| {'Phí vận chuyển':<15}| {'Voucher':<15}| {'Tổng tiền':<20}| {'Phân loại đơn hàng':<20}")
        for o in flag:
            print(f"{o.id:<12}| {o.customer_name:<20}| {o.product_name:<30}| {o.unit_price:<15}| {o.quantity:<10}| {o.shipping_fee:<15}| {o.voucher:<15}| {o.total_amount:<20}| {o.order_type:<20}")

    def add_order(self):
        while True:
            id_input = input("Nhập mã đơn hàng: ").strip()
            if not id_input:
                print("không được để trống!!!")
                continue
            for o in self.orders:
                if id_input.lower() == o.id.lower():
                    print("Mã đơn hàng đã tồn tại!!!")
                    break
            else:
                break
        while True:
            name_input = input("Nhập tên khách hàng: ").strip()
            if not name_input:
                print("không được để trống!!!")
                continue
            break

        while True:
            name_product_input = input("Nhập tên sản phẩm: ").strip()
            if not name_product_input:
                print("không được để trống!!!")
                continue
            break

        while True:
            price_input = input("Nhập giá sản phẩm: ").strip()
            if not price_input:
                print("không được để trống!!!")
                continue
            try:
                price_input = float(price_input)
                if price_input < 0:
                    print("giá phải >= 0")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!!!")
                continue

        while True:
            quantity_input = input("Nhập số lượng sản phẩm: ").strip()
            if not quantity_input:
                print("không được để trống!!!")
                continue
            try:
                quantity_input = int(quantity_input)
                if quantity_input < 1 or quantity_input > 1000:
                    print("số lượng phải từ 1 đến 1000")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!!!")
                continue
        
        while True:
            ship_input = input("Nhập phí vận chuyển sản phẩm: ").strip()
            if not ship_input:
                print("không được để trống!!!")
                continue
            try:
                ship_input = int(ship_input)
                if ship_input < 0 :
                    print("phí vận chuyển phải >=0")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!!!")
                continue
        
        while True:
            voucher_input = input("Nhập voucher sản phẩm: ").strip()
            if not voucher_input:
                print("không được để trống!!!")
                continue
            try:
                voucher_input = float(voucher_input)
                if voucher_input < 0 :
                    print("voucher phải >=0")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!!!")
                continue
        new_order = Order(id_input, name_input, name_product_input, price_input, quantity_input, ship_input,voucher_input)
        new_order.calculate_total_amount()
        new_order.classify_order

        self.orders.append(new_order)
        print("Đã thêm đơn hàng thành công!!")

    def update_order(self):
        id_input = input("Nhập mã đơn hàng cần sửa: ").strip()
        if not id_input:
            print("không được để trống!!!")
            return
        for o in self.orders:
            if id_input.lower() == o.id.lower():
                while True:
                    o.unit_price = input("Nhập giá sản phẩm: ").strip()
                    if not o.unit_price:
                        print("không được để trống!!!")
                        continue
                    try:
                        o.unit_price = float(o.unit_price)
                        if o.unit_price < 0:
                            print("giá phải >= 0")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ!!!")
                        continue

                while True:
                    o.quantity = input("Nhập số lượng sản phẩm: ").strip()
                    if not o.quantity:
                        print("không được để trống!!!")
                        continue
                    try:
                        o.quantity = int(o.quantity)
                        if o.quantity < 1 or o.quantity > 1000:
                            print("số lượng phải từ 1 đến 1000")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ!!!")
                        continue
                
                while True:
                    o.shipping_fee = input("Nhập phí vận chuyển sản phẩm: ").strip()
                    if not o.shipping_fee:
                        print("không được để trống!!!")
                        continue
                    try:
                        o.shipping_fee = int(o.shipping_fee)
                        if o.shipping_fee < 0 :
                            print("phí vận chuyển phải >=0")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ!!!")
                        continue
                
                while True:
                    o.voucher = input("Nhập voucher sản phẩm: ").strip()
                    if not o.voucher:
                        print("không được để trống!!!")
                        continue
                    try:
                        o.voucher = float(o.voucher)
                        if o.voucher < 0 :
                            print("voucher phải >=0")
                            continue
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ!!!")
                        continue
                o.calculate_total_amount()
                o.classify_order()
                print("đã cập nhật thành công!")
                return
            else:
                print("không tìm thấy đơn hàng!!!")
                return
            
    def delete_order(self):
        id_input = input("Nhập mã đơn hàng cần xóa: ").strip()
        if not id_input:
            print("không được để trống!!!")
            return
        for o in self.orders:
            if id_input.lower() == o.id.lower():
                choice = input("bạn có chắc muốn xóa Y/N: ").lower()
                match choice:
                    case "y":
                        self.orders.remove(o)
                        print("xóa đơn hàng thành công!!")
                        return
                    case "n":
                        print("đã thoát!!")
                        return
                    case _:
                        print("lựa chọn không hợp lệ!!")
        print("không tìm thấy!!")
                
    def search_order(self):
        name_input = input("Nhập tên đơn hàng hoặc tên khách hàng cần tìm: ").strip()
        if not name_input:
            print("không được để trống!!!")
            return
        search_list =[]
        for o in self.orders:
            if name_input.lower() in o.customer_name.lower() or name_input.lower() in o.product_name.lower():
                search_list.append(o)
            
        if not search_list:
            print("không tìm thấy!!!")
        else:
            self.show_all(search_list)





def menu():
    print("""
====================MENU====================
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Cập nhật đơn hàng
4. Xóa đơn hàng
5. Tìm kiếm đơn hàng
6. Thoát
============================================""")
    
def main():
    current_orders = OrderManager()
    current_orders.orders = [
        Order("o1", "nhat","áo sơ mi",100000,1,12000,10000),
        Order("o2", "sang","quần ngắn",1000000,1,12000,100000)
    ]

    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                current_orders.show_all()
            case "2":
                current_orders.add_order()
            case "3":
                current_orders.update_order()
            case "4":
                current_orders.delete_order()
            case "5":
                current_orders.search_order()
            case "6":
                print("đã thoát chương trình!!!")
                break
            case _:
                print("Lựa chọn không hợp lệ!!!")
if __name__ == "__main__":
    main()
