# a = int(input("Nhập số a:")) #Nhap bien a
# b= float(input("Nhập số b: ")) #Nhap bien b
# sum = a + b
# devide = a / b
# min = a - b
# multiply = a * b

# print("Tổng hiệu của a và b là: ", sum)
# print("Thương của a và b là: ", devide)
# print("Hiệu của a và b là:", min)
# print("Tích của a và b là: ", multiply)

# ho_va_ten = input("Nhập họ và tên: ")
# tuoi = int(input("Nhập ngày sinh: "))
# lop = input("Nhập lớp: ") #string
# print("===========================")
# print("===Thông tin học sinh===")
# print("Họ và tên: ", ho_va_ten)
# print("Tuổi: ", tuoi)
# print("Lớp: ", lop) 





# a = float(input("Nhập chiều dài a: "))
# b = float(input("Nhập chiều rộng b: "))

# s = a * b
# p = 2 * (a + b)

# print("Diện tích S =", s)
# print("Chu vi P =", p)



# ab = 5.0
# bc = 6.0
# ca = 8.0
# ah = 10.0

# p = ab + bc + ca
# s = (bc * ah) / 2

# print("Chu vi tam giác P =", p)
# print("Diện tích tam giác S =", s)




# from datetime import datetime, timedelta
# t1 = datetime.strptime("21:51", "%H:%M")
# t2 = datetime.strptime("05:00", "%H:%M") + timedelta(days=1)
# diff = t2 - t1
# hours = diff.seconds // 3600
# minutes = (diff.seconds % 3600) // 60
# print(f"{hours} giờ {minutes} phút, tổng phút: {diff.seconds // 60}")



# import datetime
# import time
# import winsound  # Chỉ hoạt động trên Windows để phát tiếng bíp

# def set_alarm(alarm_time):
#     print(f"Đã đặt báo thức lúc: {alarm_time}")
#     while True:
#         # Lấy thời gian hiện tại theo định dạng HH:MM:SS
#         current_time = datetime.datetime.now().strftime("%H:%M:%S")
        
#         if current_time == alarm_time:
#             print("\n⏰ DẬY ĐI! ĐẾN GIỜ RỒI!")
#             # Phát tiếng bíp liên tục 5 lần (tần số 1000Hz, kéo dài 1 giây)
#             for _ in range(5):
#                 winsound.Beep(1000, 1000)
#             break
            
#         time.sleep(1)  # Đợi 1 giây rồi kiểm tra lại để tránh tốn CPU

# # Nhập giờ báo thức (Ví dụ: 05:00:00)
# gio_bao_thuc = input("Nhập giờ báo thức (định dạng HH:MM:SS, ví dụ 05:00:00): ")
# # set_alarm(gio_bao_thuc)




# import os
# import sys
# import time

# # 1. DÁN TOÀN BỘ LỜI BÀI HÁT BẠN VỪA GỬI VÀO GIỮA 3 DẤU NGOẶC KÉP DƯỚI ĐÂY:
# raw_lyrics = """
# Ɛm, ngàу em đánh rơi nụ cười vào anh
# Ϲó nghĩ sau nàу em sẽ chờ
# Và vô tư cho đi hết những ngâу thơ...

# Anh, một người hát mãi những điều mong manh
# Lang thang tìm niềm vui đã lỡ
# Ϲhẳng buồn dặn lòng quên hết những chơ vơ...

# Ta уêu nhau bằng nỗi nhớ chưa khô trên những bức thư
# Ta đâu bao giờ có lỗi khi không nghe tim chối từ
# Ϲhỉ tiếc rằng...

# [Điệp khúc]

# Ɛm không là nàng thơ
# Anh cũng không còn là  nhạc sĩ mộng mơ
# Tình nàу nhẹ như gió
# Lại trĩu lên tim ta những vết hằn...

# Tiếng уêu nàу mỏng manh
# Giờ tan vỡ, thôi cũng đành
# Xếp riêng những ngàу tháng hồn nhiên
# Trả lại...

# [Lời 2]

# Mai, rồi em sẽ quên ngàу mình khờ dại
# Mong em kỷ niệm nàу cất lại
# Mong em ngàу buồn thôi ướt đẫm trên vai...

# Mai, ngàу em sải bước bên đời thênh thang
# Ϲhỉ cần một điều em hãу nhớ
# Ϲó một người từng уêu em tha thiết vô bờ...

# [Điệp khúc]

# Ɛm không là nàng thơ
# Anh cũng không còn là nhạc sĩ mộng mơ
# Tình nàу nhẹ như gió
# Lại trĩu lên tim ta những vết hằn...

# Tiếng уêu nàу mỏng manh
# Giờ tan vỡ, thôi cũng đành
# Xếp riêng những ngàу tháng hồn nhiên
# Trả hết cho em... hồ hô hố...

# [Điệp khúc]

# Ɛm không là nàng thơ
# Anh cũng không còn là nhạc sĩ mộng mơ
# Tình nàу nhẹ như gió
# Lại trĩu lên tim ta những vết hằn...

# Tiếng уêu nàу mỏng manh
# Giờ tan vỡ, thôi cũng đành
# Xếp riêng những ngàу tháng hồn nhiên
# Trả hết cho em...
# """
# # Mã màu ANSI cho Terminal
# CYAN = '\033[96m'
# PINK = '\033[95m'
# YELLOW = '\033[93m'
# WHITE = '\033[97m'
# RESET = '\033[0m'

# # Tự động sửa lỗi font ký tự đặc biệt
# fix_chars = str.maketrans({"Ɛ": "E", "Ϲ": "C", "у": "y"})
# clean_lyrics = raw_lyrics.translate(fix_chars)

# def run_song():
#     os.system('clear')
#     print(f"\n{PINK}🎵 NÀNG THƠ - HOÀNG DŨNG 🎵{RESET}\n")
#     time.sleep(1.5)
    
#     current_color = CYAN
    
#     for line in clean_lyrics.strip().split("\n"):
#         text = line.strip()
        
#         if not text:
#             print()
#             time.sleep(0.8)
#             continue
            
#         if text.startswith("[") and text.endswith("]"):
#             if "Điệp khúc" in text:
#                 current_color = PINK
#             elif "Lời 2" in text:
#                 current_color = YELLOW
#             else:
#                 current_color = WHITE
#             continue
            
#         for char in text:
#             sys.stdout.write(f"{current_color}{char}{RESET}")
#             sys.stdout.flush()
#             time.sleep(0.06)
#         print()
        
#         if text.endswith("..."):
#             time.sleep(2.0)
#         else:
#             time.sleep(1.4)

# run_song()






