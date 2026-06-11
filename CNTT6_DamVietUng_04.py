def menu():
    print("="*60)
    print("1. Hiển Thị danh sách hóa đơn\n"+
          "2. Lập hóa đơn mới tại quầy\n"+
          "3. Cập nhật thông tin hóa đơn\n"+
          "4. Hủy hóa đơn lỗi\n"+
          "5. Tìm kiếm hóa đơn\n"+
          "6. Thống kê phân loại doanh thu\n"+
          "7. Phân loại hóa đơn tự động\n"+
          "8. thoát chương trình\n"
          )
    print("="*60)
    
def show_bill(bills : list[dict]):
    if not bills:
        print("danh sach dang bị rổng")
        return
    print(f"{'ma san pham':<20} | {'tên sản phẩm':<20} | {'đơn giá sản phẩm':<20} | {'số lượng sản phẩm':<20} | {'số tiền giảm':<20} | {'tổng số tiền giảm giá':<25} | {'phân loại giá trị hóa đơn':<8}")
    for bill in bills:
        print(f"{bill.get('id'):<20} | {bill.get('name'):<20} | {bill.get('price'):<20} | {bill.get('quantity'):<20} | {bill.get('dis_price', 'chưa tính'):<20} | {bill.get('total', 'chưa tính'):<25} | {bill.get('value', 'chưa biết'):<8}")
def in_vali(prompt : str , in_type: str = "string"):
    user_input = input(prompt)
    while True:
        if not user_input:
            print("dữ liệu không được để trống")
            continue 
        if in_type == "int":
            try:
                value = int(user_input)
                if value <=0:
                    print("dữ liệu không được là số âm")
                    break
                return value
            except ValueError:
                print("dữ liệu không là số âm")
                continue
                
        if in_type == "quantity":
            try:
                value = int(user_input)
                if value <1 :
                    print("dữ liệu không được là số âm")
                    break
                return value
            except ValueError:
                print("dữ liệu không là số âm")
                continue
            
        return user_input
def rank(total)     :
    if total < 1000000: 
        return "nhỏ"
    elif total < 5000000:
        return "vừa"
    elif toatl < 15000000:
        return "lon"
    else:
        return "cao Cấp"
def add_bill(bills):
    input_bill = in_vali("nhập vào mã định danh hóa đơn")
    while True :
        for bill in bills:
            if bill.get('id').lower() == input_bill.lower():
                print("dữ liệu bị trùng nhập lại")
                continue
        else:
            name = in_vali("nhập vào tên sản phẩm")
            price = in_vali("nhập vào đơn giá", "int")
            quantity = in_vali("nhập vào số lượng sản phẩm", "quantity" )
            dis_price= in_vali("nhập vào số tiền giảm", "int")
            total= (price * quantity - dis_price) *1.1
            rank = rank(total)
            
            new_bill = {
                "name": name,
                "price": price,
                "quantity": quantity,
                "dis_price": dis_price,
                "total":total,
                "rank": rank
            }
            
            bills.append(new_bill)
            
def update_bill(bills):
    if not bills:
        print("danh sách đang rỗng")   
    input= in_vali("nhập vào id sản pham can tim: ")
    for bill in bills :
        if input.lower()==bill.get('id'):
            print("đã tìm thấy tiến hành cập nhật")
            for bill in bills:
                price = in_vali("nhập vào đơn giá", "int")
                quantity = in_vali("nhập vào số lượng sản phẩm", "quantity" )
                dis_price= in_vali("nhập vào số tiền giảm", "int")
                total= (price * quantity - dis_price) *1.1
                rank = rank(total)
                bill['price']== price
                bill['quantity']== quantity
                bill['dis_price']== dis_price
                bill['total']= total
                bill['rank']= rank
            
def remove_bill()            
            
            
                

def main():
    menu()
    while True:
        choice = input("mời bạn nhập lựa chọn")
        bills = [
            {"id": "HD001", "name":"ban phim co", "price":1800000, "quantity": 2, "dis_price":200000},
            {"id": "HD002", "name":"ban", "price":1600000, "quantity": 3, "dis_price":400000}
        ]
        match choice:
            case "1":
                show_bill(bills)
            case "2":
                add_bill(bills)
            case "3":
                update_bill(bills)
            case "4":
                remove_bill(bills)
            case "5":
                find_bill(bills)
            case "6":
                thống_kê_phan_loai(bills)
            case "7":
                auto_phan_loai(bills)
            case "8":
                print("đã thoát")
                
            case _:
                print("lựa chọn không hợp lệ")                
                
main()
    
    
    