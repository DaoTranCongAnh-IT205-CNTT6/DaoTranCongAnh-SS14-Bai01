"""
Phân tích lỗi:
    - Dòng gọi hàm: calculate_final_price(100000, 15000, 0.1).
    -> Theo định nghĩa hàm ban đầu, giá trị 15000 đang được gán cho tham số discount,

    Giá trị 0.1 đang được gán cho tham số shipping_fee
    - Việc gán sai tham số ở câu 1 đã dẫn đến công thức toán học bị sai lệch: "total = 100000 - (100000 * 15000) + 0.1" 
    -> khiến kết quả in ra là một số âm

    - Dòng lệnh final_payment = order_total + 5000 lại gây ra lỗi TypeError vì:
    Hàm calculate_final_price chỉ in kết quả nên order_total không nhận giá trị nào cả -> order_total mang giá trị None

    - Sự khác biệt giữa việc dùng print(total) và return total trong một hàm là print() chỉ dùng để in, 
    còn return dùng để trả về một giá trị (nó không in ra gì cả)

    - Trong hàm calculate_final_price dùng "return total" để nó trả về giá trị mà order_total có thể nhận được 
"""
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)
final_payment = order_total + 5000
print("Khách hàng cần thanh toán:", final_payment)