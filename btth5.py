tong_so_hoa_don = 0
tong_doanh_thu = 0
so_hoa_don_lon = 0
while True:
    tong_so_hoa_don = tong_so_hoa_don + 1
    gia_tri = int(input(f"Khách hàng {tong_so_hoa_don} - Nhập giá trị cho hóa đơn : "))
    tong_doanh_thu = tong_doanh_thu + gia_tri
    if gia_tri >= 1000000:
        so_hoa_don_lon += 1
    lua_chon = input("Có muốn nhập tiếp không? (C/K) :")
    if lua_chon == 'K':
        break
print("\n---- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ----")
print(f"Tổng số hóa đơn đã xử lý: {tong_so_hoa_don} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {tong_doanh_thu} VND.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {so_hoa_don_lon} hóa đơn.")
if so_hoa_don_lon > 0:
    ty_le = (so_hoa_don_lon / tong_so_hoa_don)*100
    print(f"Tỷ lệ hóa đơn lớn đạt {ty_le:.1f}% trên tổng số đơn hàng.")
else: 
    print("Tỷ lệ hóa đơn lớn đạt: 0.0% trên tổng số đơn hàng.")
