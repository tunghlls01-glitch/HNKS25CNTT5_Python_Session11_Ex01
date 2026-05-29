"""
    - Tuple product_info ban đầu có 4 phần tử
    - Phần tử "SP001" đang nằm ở index: 0
    - product_code = product_info[1]: lấy sai mã sản phẩm do chuyền tại index 1 vì mã sản phẩm ở index là 0
    - Phần tử "Áo polo nam" đang nằm ở index 1
    - product_name = product_info[2]: lấy sai tên sản phẩm vì index sản phẩm đang vị trí 1
    - product_length = product_info.length() lỗi vì không hiểu .length(), phải dùng len() để đếm số phần tử trong tuple
    - product_info[3] = 279000: Tuple là kiểu dữ liệu immutable (bất biến), nên không thể thay đổi trực tiếp phần tử sau khi tạo.
    - muốn cập nhật phải viết tuple mới và cuối ghi giá trị khác
"""
# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info =  ("SP001", "Áo polo nam", "Size L", 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)