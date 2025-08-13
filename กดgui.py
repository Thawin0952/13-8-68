from tkinter import *

root = Tk()
root.title("Hello world")
root.geometry("500x500")
root.configure(bg="black")  # เปลี่ยนพื้นหลังของหน้าต่างให้เข้ากับ label

# ฟังก์ชันสำหรับแสดงข้อความ
def showMessage():
    label_name.config(text="ชื่อ : ธาวิน ลาภสมบัติศิริ")
    label_class.config(text="ชั้น : ม.5/8")
    label_number.config(text="เลขที่ : 24")

# ป้ายข้อความ (สร้างไว้ก่อน แล้วเปลี่ยนข้อความภายหลัง)
label_name = Label(root, text="", fg="white", bg="black", font=("TH SarabunPSK", 20))
label_name.pack(pady=5)

label_class = Label(root, text="", fg="white", bg="black", font=("TH SarabunPSK", 20))
label_class.pack(pady=5)

label_number = Label(root, text="", fg="white", bg="black", font=("TH SarabunPSK", 20))
label_number.pack(pady=5)

# ปุ่มกด
btn1 = Button(root, text="แสดงข้อมูล", command=showMessage, font=("TH SarabunPSK", 16))
btn1.pack(pady=20)

root.mainloop()
