# Phân tích lỗi 
# Sau khi chạy dòng lệnh delivery_orders.insert(0, "GE000")
# Phần tử "GE000" được chèn vào vị trí đầu tiên , các phần tử cũ còn lại bị đẩy lùi sang bên phải 1 vị trí.

# dòng lệnh delivery_orders[1] = "GE002-UPDATED" sửa sai đơn hàng cần cập nhật
# Vì sau khi chèn "GE000" vào đầu, chỉ số của toàn bộ phần tử phía sau đã tăng lên 1 đơn vị.
# => "GE001" nằm ở index 1, còn "GE002" đã chuyển sang nằm ở index 2.
# dẫn đến việc câu lệnh ghi đè nhầm "GE001" thay vì "GE002"

# dòng lệnh delivery_orders.remove(3) gây lỗi vì :
# vì phương thức remove() dùng để xóa theo giá trị của phần tử, không phải xóa theo chỉ số

# Phương thức remove() xóa phần tử theo giá trị.
# delivery_orders.remove("GE003-CANCEL")
# Phương thức pop() dùng để xóa phần tử cuối cùng ra khỏi danh sách và trả về chính phần tử vừa bị xóa đó
# vì mới chỉ gọi lệnh xóa delivery_orders.pop() chứ chưa gán nó vào bất kỳ biến nào dẫn đến transferred_order chưa từng được tạo ra trong bộ nhớ 
# Muốn lưu lại, ta cần viết lệnh gán: transferred_order = delivery_orders.pop()


delivery_orders = ["GE001", "GE002", "GE003-CANCEL"] 
# thêm 
delivery_orders.append("GE004")
# chèn
delivery_orders.insert(0,"GE000")
# Sửa
delivery_orders[2]= "GE002-UPDATE"
# Xóa 
delivery_orders.remove("GE003-CANCEL")
# lấy đơn cuối cùng để bàn giao
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)