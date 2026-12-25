from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageOps ,ImageEnhance ,ImageFilter
from tkinter import messagebox
import mysql.connector
import cv2
import os


class Help_desk:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #===========Image=============

        img_top = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image/img 2.jpg")
        img_top = img_top.resize((1540,750), Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=70, width=1540, height=750)

        title_lbl = Label(self.root,text="HELP DESK",font=("times new roman", 30, "bold"),fg="Darkblue",bg="white")
        title_lbl.place(x=0, y=0, width=1540, height=70)

        dev_label=Label(f_lbl,text="Email:nehairfan28052006@gmail.com",font=("times new roman",20,"bold"),fg="darkblue",bg="white")
        dev_label.place(x=540,y=210)



        #================Main Program================

if __name__ == "__main__":
    root = Tk()
    obj = Help_desk(root)
    root.mainloop()
