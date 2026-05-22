# câu 1
price = int(input('nhập vào đơn giá sản phẩm: '))
quantity = int(input("nhập số lượng sản phẩm: "))
total_price = price * quantity
if total_price >= 1_000_000:
    total_price = int(total_price + (total_price * 0,1))
else:
    total_price = total_price
print(f"số tiền mà quý khách phải thanh toán là: {total_price}")
# câu 2
count = int(0)
for i in range(1, 4, 1):
    if count == 3:
        print("Tài khoản đã bị khóa!")
        break
    while True:
        password = int(input('nhập mật khẩu: '))
        if password == 123456 :
            print("đăng nhập thành công!")
        else:
            print("Mật khẩu sai ,vui lòng nhập lại!")
            count += 1
# câu 3:
total_sp = int(input("nhập số lượng: "))
valid_sp = 0
count = 0
for i in range(1,(total_sp + 1), 1 ):
    valid_sp = int(input('nhập số thùng hàng '))
    if valid_sp < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        count += 0
    elif valid_sp == 0:
        print('Chươngtrìnhhiểulàđãkiểmđếmxongvàkếtthúcquátrìnhnhập')
        break
    else :
        print("thêm thùng hàng")
        count += 1
print(f"số lượng thùng hàng đã đếm {count}")
print(f'số lượng sp {valid_sp}')