from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageOps
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np

class Train:

    def __init__(self, root):

        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #===========Title==============
        title_lbl = Label(self.root, text="TRAIN DATA SET", font=("times new roman", 35, "bold"), bg="white", fg="darkblue")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        #===========Top Image=============
        img_top = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\63ab3d31-2bf9-4de4-a4c2-deefa5eef3a1.png")
        img_top = img_top.resize((1530, 341), Image.Resampling.LANCZOS)

        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=45, width=1530, height=320)

        #=========button ========

        b1_1 = Button(self.root, text="TRAIN DATA", command=self.train_classifier, cursor="hand2", font=("times new roman", 30, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=0, y=360, width=1530, height=60)

        #===========bottom Image=============

        img_bottom = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\Facial-Recognition-GettyImages-1190624951.webp")
        img_bottom = ImageOps.fit(img_bottom, (1530, 390), method=Image.Resampling.LANCZOS)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)

        f_lbl = Label(self.root, image=self.photoimg_bottom)
        f_lbl.place(x=0, y=415, width=1530, height=370)

    #================Functions================

    def train_classifier(self):

        data_dir = "data"
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        faces = []
        ids = []

        for image in path:
            img = cv2.imread(image, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue
        #==================Resize face image for consistent training=========
            img = cv2.resize(img, (200, 200))
            imageNp = np.array(img, 'uint8')
            id = int(os.path.split(image)[1].split('.')[1])
            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training", imageNp)
            cv2.waitKey(1)
        if len(faces) == 0:
            messagebox.showerror("Error", "No training images found!")
            cv2.destroyAllWindows()
            return
        ids = np.array(ids)

        #===========Train the classifier and save============

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed!!")

#================Main Program================

if __name__ == "__main__":

    root = Tk()
    obj = Train(root)
    root.mainloop()