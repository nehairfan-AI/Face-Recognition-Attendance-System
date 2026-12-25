from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
from datetime import datetime
from collections import Counter, deque
import cv2
import csv
import os

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        self.predictions = deque(maxlen=15)

        #===========Title==============
        title_lbl = Label(root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="darkblue", fg="white")
        title_lbl.place(x=0, y=0, width=1530, height=70)

        #===========Background Image==============
        img = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\d048d6f3-3702-4ef1-a65b-a20f3a586cce.png")
        img = img.resize((1530, 700), Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img)

        f_lbl = Label(root, image=self.photoimg_top)
        f_lbl.place(x=0, y=70, width=1530, height=730)

        Button(f_lbl, text="Face Recognition", command=self.face_recog, cursor="hand2", font=("times new roman", 18, "bold"), bg="white", fg="darkblue").place(x=1071, y=510, width=220, height=40)

    #===========Mark Attendance==============
    def mark_attendence(self, sid, reg_no, n, d):
        now = datetime.now()
        date = now.strftime("%d/%m/%Y")
        time = now.strftime("%H:%M:%S")

        try:
            rows = []
            if os.path.exists("Neha.csv"):
                with open("Neha.csv", "r", newline="") as f:
                    rows = list(csv.reader(f))

            for i, entry in enumerate(rows):
                if len(entry) >= 7 and entry[1].strip() == str(reg_no).strip() and entry[5] == date:
                    if entry[6].strip().lower() == "present":
                        return
                    rows[i] = [sid, reg_no, n, d, time, date, "Present"]
                    break
            else:
                rows.append([sid, reg_no, n, d, time, date, "Present"])

            with open("Neha.csv", "w", newline="") as f:
                csv.writer(f).writerows(rows)

        except PermissionError:
            messagebox.showerror("File Access Error", "Please close Neha.csv in Excel and try again.")

    #===========Mark Absent==============
    def mark_absent(self, my_cursor):
        today = datetime.now().strftime("%d/%m/%Y")

        try:
            my_cursor.execute("SELECT roll_no, registration_no, name, department FROM student")
            students = my_cursor.fetchall()
            rows = []

            if os.path.exists("Neha.csv"):
                with open("Neha.csv", "r", newline="") as f:
                    rows = list(csv.reader(f))

            marked_students = set()

            for entry in rows:
                if len(entry) >= 7 and entry[5] == today:
                    marked_students.add(entry[1].strip())

            for sid, reg_no, name, department in students:
                if str(reg_no).strip() not in marked_students:
                    rows.append([sid, reg_no, name, department, "-", today, "Absent"])

            with open("Neha.csv", "w", newline="") as f:
                csv.writer(f).writerows(rows)

            messagebox.showinfo("Success", "Present and Absent attendance saved successfully!")

        except PermissionError:
            messagebox.showerror("File Access Error", "Please close Neha.csv in Excel and try again.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    #===========Face Recognition==============
    def face_recog(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="Irfan1122*", database="face_attendance")
            my_cursor = conn.cursor()
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", str(e))
            return

        faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

        if faceCascade.empty():
            messagebox.showerror("Error", "Face cascade file not found!")
            my_cursor.close()
            conn.close()
            return

        clf = cv2.face.LBPHFaceRecognizer_create()

        try:
            clf.read("classifier.xml")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            my_cursor.close()
            conn.close()
            return

        video_cap = cv2.VideoCapture(0)

        if not video_cap.isOpened():
            messagebox.showerror("Error", "Camera not found!")
            my_cursor.close()
            conn.close()
            return

        self.predictions.clear()
        locked_student_id = None
        missing_frames = 0

        try:
            while True:
                ret, img = video_cap.read()
                if not ret:
                    break

                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                features = faceCascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=8, minSize=(100, 100))

                if len(features) == 1:
                    missing_frames = 0
                    x, y, w, h = features[0]
                    face = gray[y:y+h, x:x+w]
                    face = cv2.resize(face, (200, 200))

    #===========Identity Verification==============
                    if locked_student_id is None:
                        student_id, distance = clf.predict(face)
                        print("Predicted ID:", student_id, "Distance:", distance)

                        self.predictions.append(student_id if distance < 60 else None)
                        valid = [p for p in self.predictions if p is not None]
                        counts = Counter(valid)

                        if counts:
                            best_id, count = counts.most_common(1)[0]
                            if count >= 12:
                                locked_student_id = best_id

    #===========Student Details==============
                    if locked_student_id is not None:
                        my_cursor.execute("SELECT roll_no, registration_no, name, department FROM student WHERE id=%s", (int(locked_student_id),))
                        result = my_cursor.fetchone()

                        if result:
                            sid, reg_no, n, d = result

                            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)
                            cv2.putText(img, f"Student ID: {sid}", (x, y-85), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Reg No: {reg_no}", (x, y-60), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Name: {n}", (x, y-35), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Department: {d}", (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)

                            self.mark_attendence(sid, reg_no, n, d)
                        else:
                            locked_student_id = None
                            self.predictions.clear()

    #===========Invalid Face==============
                    else:
                        if len(self.predictions) >= 15:
                            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 3)
                            cv2.putText(img, "Invalid", (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)
                        else:
                            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 165, 255), 3)
                            cv2.putText(img, "Checking Identity...", (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 165, 255), 2)

    #===========Multiple Faces==============
                elif len(features) > 1:
                    self.predictions.clear()
                    locked_student_id = None
                    missing_frames = 0
                    cv2.putText(img, "Multiple Faces Detected", (30, 50), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)

                    for (x, y, w, h) in features:
                        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 2)

    #===========No Face Detected==============
                else:
                    missing_frames += 1
                    if missing_frames >= 30:
                        locked_student_id = None
                        self.predictions.clear()

                cv2.putText(img, "Press ENTER to Finish Attendance", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                cv2.imshow("Welcome To Face Recognition", img)

    #===========Finish Attendance==============
                if cv2.waitKey(1) == 13:
                    self.mark_absent(my_cursor)
                    break

        finally:
            video_cap.release()
            cv2.destroyAllWindows()
            my_cursor.close()
            conn.close()

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()