from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import tkinter
from student import Student
import os
from time import strftime
from datetime import datetime
from train import Train
from face_recognition import Face_Recognition
from Attendance import Attendance
from analytics import Analytics
from help_desk import Help_desk

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #========== Background Image ==========
        img = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\full 1.jpg")
        img = img.resize((1540, 790))
        self.photoimg = ImageTk.PhotoImage(img)
        bg_img = Label(self.root, image=self.photoimg)
        bg_img.place(x=0, y=0, width=1540, height=790)

        #========== Time ==========
        lbl = Label(bg_img, font=("times new roman", 17, "bold"), foreground="white", background="black")
        lbl.place(x=5, y=80, width=200, height=40)

        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text=string)
            lbl.after(1000, time)
        time()

        #========== Student Button ==========
        img2 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\detail.jpg")
        img2 = img2.resize((220, 220))
        self.photoimg2 = ImageTk.PhotoImage(img2)

        b1 = Button(bg_img, image=self.photoimg2, command=self.student_details, cursor="hand2")
        b1.place(x=300, y=150, width=220, height=220)

        b1_1 = Button(bg_img, text="Student Details", command=self.student_details, cursor="hand2", font=("times new roman", 15, "bold"), bg="skyblue", fg="black")
        b1_1.place(x=300, y=350, width=220, height=40)

        #========== Face Detector Button ==========
        img3 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\face recogni.jpg")
        img3 = img3.resize((220, 220))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        b1 = Button(bg_img, image=self.photoimg3, cursor="hand2", command=self.face_data)
        b1.place(x=600, y=150, width=220, height=220)

        b1_1 = Button(bg_img, text="Face Detector", cursor="hand2", command=self.face_data, font=("times new roman", 15, "bold"), bg="skyblue", fg="black")
        b1_1.place(x=600, y=350, width=220, height=40)

        #========== Attendance Button ==========
        img4 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\face attendance.jpg")
        img4 = img4.resize((220, 220))
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1 = Button(bg_img, image=self.photoimg4, cursor="hand2", command=self.attendance_data)
        b1.place(x=900, y=150, width=220, height=220)

        b1_1 = Button(bg_img, text="Attendance", cursor="hand2", command=self.attendance_data, font=("times new roman", 15, "bold"), bg="skyblue", fg="black")
        b1_1.place(x=900, y=350, width=220, height=40)

        #========== Help Desk Button ==========
        img5 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\help desk.png")
        img5 = img5.resize((220, 220))
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1 = Button(bg_img, image=self.photoimg5, cursor="hand2", command=self.help_desk_data)
        b1.place(x=1200, y=150, width=220, height=220)

        b1_1 = Button(bg_img, text="Help desk", cursor="hand2", command=self.help_desk_data, font=("times new roman", 15, "bold"), bg="skyblue", fg="black")
        b1_1.place(x=1200, y=350, width=220, height=40)

        #========== Train Data Button ==========
        img6 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\train data.jpg")
        img6 = img6.resize((220, 220))
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1 = Button(bg_img, image=self.photoimg6, cursor="hand2", command=self.train_data)
        b1.place(x=300, y=450, width=220, height=220)

        b1_1 = Button(bg_img, text="Train data", cursor="hand2", command=self.train_data, font=("times new roman", 15, "bold"), bg="skyblue", fg="black")
        b1_1.place(x=300, y=650, width=220, height=40)

        #========== Photos Button ==========
        img7 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\photos.jpg")
        img7 = img7.resize((220, 220))
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b1 = Button(bg_img, image=self.photoimg7, cursor="hand2", command=self.open_img)
        b1.place(x=600, y=450, width=220, height=220)

        b1_1 = Button(bg_img, text="Photos", cursor="hand2", command=self.open_img, font=("times new roman", 15, "bold"), bg="skyblue", fg="black")
        b1_1.place(x=600, y=650, width=220, height=40)

        #========== Analytics Button ==========
        img8 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image/analytics.webp")
        img8 = img8.resize((220, 220))
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1 = Button(bg_img, image=self.photoimg8, cursor="hand2", command=self.analytics_data)
        b1.place(x=900, y=450, width=220, height=220)

        b1_1 = Button(bg_img, text="Analytics", cursor="hand2", command=self.analytics_data, font=("times new roman", 15, "bold"), bg="skyblue", fg="black")
        b1_1.place(x=900, y=650, width=220, height=40)

        #========== Exit Button ==========
        img9 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\exit.jpg")
        img9 = img9.resize((220, 220))
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b1 = Button(bg_img, image=self.photoimg9, cursor="hand2", command=self.iExit)
        b1.place(x=1200, y=450, width=220, height=220)

        b1_1 = Button(bg_img, text="Exit", cursor="hand2", command=self.iExit, font=("times new roman", 15, "bold"), bg="skyblue", fg="black")
        b1_1.place(x=1200, y=650, width=220, height=40)

    #========== Button Functions ==========
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    #========== Analytics Function ==========
    def analytics_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Analytics(self.new_window)

    def help_desk_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Help_desk(self.new_window)

    #========== Open Images ==========
    def open_img(self):
        os.startfile("data")

    #========== Exit ==========
    def iExit(self):
        answer = tkinter.messagebox.askyesno("Face Recognition", "Are you sure you want to exit this application?", parent=self.root)
        if answer:
            self.root.destroy()

#========== Main Function ==========
if __name__ == "__main__":
    from login import Login
    root = Tk()
    obj = Login(root)
    root.mainloop()