total = 0
count = 0

for i in range(1,8):
    money = float(input(f"Nhập doanh thu ngày {i}: "))
    total += money
    if money >= 5000000:
        count += 1

avg = total / 7
print("\n===== THỐNG KÊ =====")
print(f"Tổng doanh thu: {total} VND")
print(f"Trung bình: {avg} VND")
print(f"Số ngày đạt mục tiêu: {count}")