tong_doanh_thu = 0
so_ngay_dat_muc_tieu = 0

for i in range(1, 8): 
    doanh_thu = int(input(f"Nhập doanh thu Ngày {i}: "))
    tong_doanh_thu += doanh_thu
    
    if doanh_thu >= 5000000:
        so_ngay_dat_muc_tieu += 1

doanh_thu_trung_binh = tong_doanh_thu / 7


print("\n--- Kết quả ---")
print(f"Tổng doanh thu cả tuần: {tong_doanh_thu:,} VND")
print(f"Doanh thu trung bình mỗi ngày: {doanh_thu_trung_binh:,.0f} VND")
print(f"Số ngày có doanh thu >= 5,000,000 VND: {so_ngay_dat_muc_tieu}")
