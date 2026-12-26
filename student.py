from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os

class Student:

    def __init__(self, root):

        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Management System")

        #========variables==============

        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_sems = StringVar()
        self.var_Id = StringVar()
        self.var_name = StringVar()
        self.var_div = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_reg = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
        self.var_radio1 = StringVar()
        self.var_db_id = StringVar()

        # First Image
        img1 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\student detail 2.jpg")
        img1 = img1.resize((510, 160))
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=0, y=0, width=510, height=160)

        # Second Image
        img2 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\student detail 1.jpg")
        img2 = img2.resize((510, 160))
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=510, y=0, width=510, height=160)

        # Third Image
        img3 = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\Student-Management-System.webp")
        img3 = img3.resize((510, 160))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        f_lbl = Label(self.root, image=self.photoimg3)
        f_lbl.place(x=1020, y=0, width=510, height=160)

        # Background Image
        img = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\2.jpg")
        img = img.resize((1530, 630))
        self.photoimg = ImageTk.PhotoImage(img)

        bg_img = Label(self.root, image=self.photoimg)
        bg_img.place(x=0, y=160, width=1530, height=630)

        # Title
        title_lbl = Label(bg_img,text="STUDENT MANAGEMENT SYSTEM",font=("times new roman", 35, "bold"),bg="white",fg="darkblue")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        # Main Frame
        main_frame = Frame(bg_img, bd=2, bg="white", relief=RIDGE)
        main_frame.place(x=20, y=55, width=1480, height=550)

        # Left Label Frame
        left_frame = LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman", 12, "bold"))
        left_frame.place(x=10, y=10, width=730, height=530)

        # Current Course
        current_course_frame = LabelFrame(left_frame,bd=2,bg="white",relief=RIDGE,text="Current course Information",font=("times new roman", 12, "bold"))
        current_course_frame.place(x=4, y=30, width=720, height=120)

        # Department
        dep_label = Label(current_course_frame,text="Department",font=("times new roman", 13, "bold"),bg="white")
        dep_label.grid(row=0, column=0, padx=10, sticky=W)

        dep_combo = ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman", 12, "bold"),state="readonly",width=20)

        dep_combo["values"] = ("Select Department","Computer Science","Artificial Intelligence","Data Science","Software Engineering","Business","Mechanical Engineering")

        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=2, pady=10, sticky=W)

        # Course
        course_label = Label(current_course_frame,text="Course",font=("times new roman", 13, "bold"),bg="white")
        course_label.grid(row=0, column=2, padx=10, pady=10, sticky=W)

        course_combo = ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman", 12, "bold"),state="readonly",width=20)

        course_combo["values"] = ("Select course", "BsCS", "BsAI","BsDS", "BsSE", "BBA", "BsME")

        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=2, pady=10, sticky=W)

        # Year
        year_label = Label(current_course_frame,text="Year",font=("times new roman", 13, "bold"),bg="white")
        year_label.grid(row=1, column=0, padx=10, pady=10, sticky=W)

        year_combo = ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman", 12, "bold"),state="readonly",width=20)

        year_combo["values"] = ("Select Year", "2023-24", "2025-26","2026-27", "2027-28")

        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=2, pady=10, sticky=W)

        # Semester
        semester_label = Label(current_course_frame,text="Semester",font=("times new roman", 13, "bold"),bg="white")
        semester_label.grid(row=1, column=2, padx=10, pady=10, sticky=W)

        semester_combo = ttk.Combobox(current_course_frame,textvariable=self.var_sems,font=("times new roman", 12, "bold"),state="readonly",width=20)

        semester_combo["values"] = ("Select Semester", "01", "02","03", "04", "05", "06")

        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=2, pady=10, sticky=W)

        # Class Student Information
        class_student_frame = LabelFrame(left_frame,bd=2,bg="white",relief=RIDGE,text="Student Information",font=("times new roman", 12, "bold"))
        class_student_frame.place(x=4, y=160, width=720, height=340)

        # Student ID
        studentId_label = Label(class_student_frame,text="Student ID:",font=("times new roman", 13, "bold"),bg="white")
        studentId_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)

        studentId_entry = ttk.Entry(class_student_frame,textvariable=self.var_Id,width=20,font=("times new roman", 13, "bold"))
        studentId_entry.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        # Student Name
        studentName_label = Label(class_student_frame,text="Student Name:",font=("times new roman", 13, "bold"),bg="white")
        studentName_label.grid(row=0, column=2, padx=10, pady=5, sticky=W)

        studentName_entry = ttk.Entry(class_student_frame,textvariable=self.var_name,width=20,font=("times new roman", 13, "bold"))
        studentName_entry.grid(row=0, column=3, padx=10, pady=5, sticky=W)

        # Class Division
        class_div_label = Label(class_student_frame,text="Class Division:",font=("times new roman", 13, "bold"),bg="white")
        class_div_label.grid(row=1, column=0, padx=10, pady=5, sticky=W)

        div_combo = ttk.Combobox(class_student_frame,textvariable=self.var_div,font=("times new roman", 12, "bold"),state="readonly",width=20)

        div_combo["values"] = ("Select Division","A", "B", "C")
        div_combo.current(0)
        div_combo.grid(row=1, column=1, padx=10, pady=10, sticky=W)

        # Registration Number
        reg_no_label = Label(class_student_frame,text="Reg No:",font=("times new roman", 13, "bold"),bg="white")
        reg_no_label.grid(row=1, column=2, padx=10, pady=5, sticky=W)

        reg_no_entry = ttk.Entry(class_student_frame,textvariable=self.var_reg,width=20,font=("times new roman", 13, "bold"))
        reg_no_entry.grid(row=1, column=3, padx=10, pady=5, sticky=W)

        # Gender
        gender_label = Label(class_student_frame,text="Gender:",font=("times new roman", 13, "bold"),bg="white")
        gender_label.grid(row=2, column=0, padx=10, pady=5, sticky=W)

        gender_combo = ttk.Combobox(class_student_frame,textvariable=self.var_gender,font=("times new roman", 12, "bold"),state="readonly",width=20)

        gender_combo["values"] = ("Select Gender","Male", "Female", "Other")
        gender_combo.current(0)
        gender_combo.grid(row=2, column=1, padx=10, pady=10, sticky=W)

        # DOB
        dob_label = Label(class_student_frame,text="DOB:",font=("times new roman", 13, "bold"),bg="white")
        dob_label.grid(row=2, column=2, padx=10, pady=5, sticky=W)

        dob_entry = ttk.Entry(class_student_frame,textvariable=self.var_dob,width=20,font=("times new roman", 13, "bold"))
        dob_entry.grid(row=2, column=3, padx=10, pady=5, sticky=W)

        # Email
        email_label = Label(class_student_frame,text="Email:",font=("times new roman", 13, "bold"),bg="white")
        email_label.grid(row=3, column=0, padx=10, pady=5, sticky=W)

        email_entry = ttk.Entry(class_student_frame,textvariable=self.var_email,width=20,font=("times new roman", 13, "bold"))
        email_entry.grid(row=3, column=1, padx=10, pady=5, sticky=W)

        # Phone Number
        phone_label = Label(class_student_frame,text="Phone No:",font=("times new roman", 13, "bold"),bg="white")
        phone_label.grid(row=3, column=2, padx=10, pady=5, sticky=W)

        phone_entry = ttk.Entry(class_student_frame,textvariable=self.var_phone,width=20,font=("times new roman", 13, "bold"))
        phone_entry.grid(row=3, column=3, padx=10, pady=5, sticky=W)

        # Address
        address_label = Label(class_student_frame,text="Address:",font=("times new roman", 13, "bold"),bg="white")
        address_label.grid(row=4, column=0, padx=10, pady=5, sticky=W)

        address_entry = ttk.Entry(class_student_frame,textvariable=self.var_address,width=20,font=("times new roman", 13, "bold"))
        address_entry.grid(row=4, column=1, padx=10, pady=5, sticky=W)

        # ================Teacher Name============
        teacher_label = Label(class_student_frame,text="Teacher Name:",font=("times new roman", 13, "bold"),bg="white")
        teacher_label.grid(row=4, column=2, padx=10, pady=5, sticky=W)

        teacher_entry = ttk.Entry(class_student_frame,textvariable=self.var_teacher,width=20,font=("times new roman", 13, "bold"))
        teacher_entry.grid(row=4, column=3, padx=10, pady=5, sticky=W)

        # ===========Radio Buttons===========
        radionbtn1 = ttk.Radiobutton(class_student_frame,text="Take Photo Sample",variable=self.var_radio1,value="Yes")
        radionbtn1.grid(row=6, column=0)

        radionbtn2 = ttk.Radiobutton(class_student_frame,text="No Photo Sample",variable=self.var_radio1,value="No")
        radionbtn2.grid(row=6, column=1)

        #=============== Button Frame================
        btn_frame = Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0, y=260, width=715, height=40)

        save_btn = Button(btn_frame,text="Save",command=self.add_data,width=17,font=("time new roman", 13, "bold"),bg="dark blue",fg="white")
        save_btn.grid(row=0, column=0)

        update_btn = Button(btn_frame,text="Update",command=self.update_data,width=17,font=("time new roman", 13, "bold"),bg="dark blue",fg="white")
        update_btn.grid(row=0, column=1)

        delete_btn = Button(btn_frame,text="Delete",command=self.delete_data,width=17,font=("time new roman", 13, "bold"),bg="dark blue",fg="white")
        delete_btn.grid(row=0, column=2)

        reset_btn = Button(btn_frame,text="Reset",command=self.reset_data,width=17,font=("time new roman", 13, "bold"),bg="dark blue",fg="white")
        reset_btn.grid(row=0, column=3)

        btn_frame1 = Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame1.place(x=0, y=225, width=715, height=35)

        take_btn = Button(btn_frame1,text="Take Photo Sample",width=35,font=("time new roman", 13, "bold"),bg="dark blue",fg="white",command=self.generate_dataset)
        take_btn.grid(row=0, column=0)

        update_photo_btn = Button(btn_frame1,text="Update Photo Sample",width=35,font=("time new roman", 13, "bold"),bg="dark blue",fg="white")
        update_photo_btn.grid(row=0, column=1)

        #================= Right Label Frame===============
        right_frame = LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman", 13, "bold"))
        right_frame.place(x=750, y=10, width=720, height=530)

        #================== Search System===============
        Search_frame = LabelFrame(right_frame,bd=2,bg="white",relief=RIDGE,text="Search System",font=("times new roman", 12, "bold"))
        Search_frame.place(x=4, y=30, width=710, height=70)

        search_label = Label(Search_frame,text="Search By:",font=("times new roman", 14, "bold"),bg="navy blue",fg="white")
        search_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)

        search_combo = ttk.Combobox(Search_frame,font=("times new roman", 13, "bold"),state="readonly",width=15)
        search_combo["values"] = ("Select", "Reg_No", "Phone_No", "Name", "Address")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=2, pady=10, sticky=W)

        search_entry = ttk.Entry(Search_frame,width=15,font=("times new roman", 13, "bold"))
        search_entry.grid(row=0, column=2, padx=10, pady=5, sticky=W)

        search_btn = Button(Search_frame,text="Search",width=12,font=("time new roman", 12, "bold"),bg="dark blue",fg="white")
        search_btn.grid(row=0, column=3, padx=4)

        showAll_btn = Button(Search_frame,text="Show All",width=12,font=("time new roman", 12, "bold"),bg="dark blue",fg="white")
        showAll_btn.grid(row=0, column=4)

        # Table Frame
        table_frame = Frame(right_frame,bd=2,bg="white",relief=RIDGE)
        table_frame.place(x=5, y=110, width=710, height=390)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(
            table_frame,
            columns=("db_id", "dep", "Id", "name", "reg", "sems","course", "year", "div", "dob", "gender","email", "phone", "address", "teacher", "photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("db_id", text="Database ID")
        self.student_table.heading("dep", text="Department")
        self.student_table.heading("Id", text="Student ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("reg", text="Reg No")
        self.student_table.heading("sems", text="Semester")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("div", text="Division")
        self.student_table.heading("dob", text="DOB")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("phone", text="Phone No")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("teacher", text="Teacher")
        self.student_table.heading("photo", text="Photosample status")

        self.student_table["show"] = "headings"

        self.student_table.column("db_id", width=0, minwidth=0, stretch=False)
        self.student_table.column("dep", width=120)
        self.student_table.column("Id", width=100)
        self.student_table.column("name", width=100)
        self.student_table.column("reg", width=100)
        self.student_table.column("sems", width=100)
        self.student_table.column("course", width=100)
        self.student_table.column("year", width=100)
        self.student_table.column("gender", width=100)
        self.student_table.column("div", width=100)
        self.student_table.column("dob", width=100)
        self.student_table.column("email", width=110)
        self.student_table.column("phone", width=100)
        self.student_table.column("address", width=100)
        self.student_table.column("teacher", width=100)
        self.student_table.column("photo", width=120)

        self.student_table.pack(fill=BOTH, expand=1)

        self.student_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()

    #======================Add Data===================

    def add_data(self):

        if self.var_name.get() == "" or self.var_Id.get() == "":
            messagebox.showerror(
                "Error",
                "Name and Student ID are required",
                parent=self.root
            )

        else:
            conn = None
            my_cursor = None

            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    user=os.getenv("DB_USER"),
                    password=os.getenv("DB_PASSWORD"),
                    database="face_attendance",
                    use_pure=True
                )

                my_cursor = conn.cursor()

                my_cursor.execute("INSERT INTO student ""(name, roll_no, department, course, year, semester, ""division, gender, dob, registration_no, email, ""phone, address, teacher, photo_sample) ""VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_name.get(),
                        self.var_Id.get(),
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_sems.get(),
                        self.var_div.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_reg.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get()
                    ))

                conn.commit()
                self.fetch_data()

                messagebox.showinfo("Success","Student details saved successfully!",parent=self.root)
                
            except Exception as es:
                messagebox.showerror("Error",f"Due To: {str(es)}",parent=self.root)
            finally:
                if my_cursor is not None:
                    my_cursor.close()
                if conn is not None:
                    conn.close()

    #===================Fetch Data====================

    def fetch_data(self):
        conn = None
        my_cursor = None
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Irfan1122*",
                database="face_attendance",
                use_pure=True)
            my_cursor = conn.cursor()

            my_cursor.execute("""SELECT id, department, roll_no, name, registration_no,semester, course, year, division, dob, gender,email, phone, address, teacher, photo_sample FROM student""")
            data = my_cursor.fetchall()

            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("", END, values=i)
        except Exception as es:
            print("Fetch Data Error:", es)
        finally:
            if my_cursor is not None:
                my_cursor.close()
            if conn is not None:
                conn.close()

    #===========Get Cursor=============

    def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus()
        if not cursor_focus:
            return
        content = self.student_table.item(cursor_focus)
        data = content["values"]
        if not data:
            return

        self.var_db_id.set(data[0])
        self.var_dep.set(data[1])
        self.var_Id.set(data[2])
        self.var_name.set(data[3])
        self.var_reg.set(data[4])
        self.var_sems.set(data[5])
        self.var_course.set(data[6])
        self.var_year.set(data[7])
        self.var_div.set(data[8])
        self.var_dob.set(data[9])
        self.var_gender.set(data[10])
        self.var_email.set(data[11])
        self.var_phone.set(data[12])
        self.var_address.set(data[13])
        self.var_teacher.set(data[14])
        self.var_radio1.set(data[15])

    #===========Update Function============

    def update_data(self):

        if self.var_name.get() == "" or self.var_Id.get() == "":
            messagebox.showerror("Error","Name and Student ID are required",parent=self.root)

        elif self.var_db_id.get() == "":
            messagebox.showerror("Error","Please select a student record from the table first",parent=self.root)
        else:
            conn = None
            my_cursor = None
            try:
                Update = messagebox.askyesno("Update","Do you want to update this student details?",parent=self.root)
                if not Update:
                    return
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="Irfan1122*",
                    database="face_attendance",
                    use_pure=True)

                my_cursor = conn.cursor()

                my_cursor.execute("SELECT id FROM student WHERE id=%s",(self.var_db_id.get(),))

                record = my_cursor.fetchone()

                if record is None:
                    messagebox.showwarning("Warning","No matching student record found!",parent=self.root)
                    return

                my_cursor.execute("UPDATE student SET name=%s, roll_no=%s, department=%s, course=%s, ""year=%s, semester=%s, division=%s, gender=%s, dob=%s, ""registration_no=%s, email=%s, phone=%s, address=%s, ""teacher=%s, photo_sample=%s WHERE id=%s",
                    (
                        self.var_name.get(),
                        self.var_Id.get(),
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_sems.get(),
                        self.var_div.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_reg.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                        self.var_db_id.get()
                    )
                )
                conn.commit()
                self.fetch_data()

                messagebox.showinfo("Success","Student details successfully updated!",parent=self.root)

            except Exception as es:
                messagebox.showerror("Error",f"Due To: {str(es)}",parent=self.root)

            finally:
                if my_cursor is not None:
                    my_cursor.close()

                if conn is not None:
                    conn.close()

#============delete function==================

    def delete_data(self):

        if self.var_db_id.get() == "":
            messagebox.showerror("Error","Please select a student from the table first",parent=self.root)

        else:
            try:
                delete = messagebox.askyesno("Student Delete page","Do you want to delete this student?",parent=self.root)

                if not delete:
                    return

                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="Irfan1122*",
                    database="face_attendance",
                    use_pure=True
                )

                my_cursor = conn.cursor()

                sql = "DELETE FROM student WHERE id=%s"
                val = (self.var_db_id.get(),)

                my_cursor.execute(sql, val)

                conn.commit()
                self.fetch_data()
                self.var_db_id.set("")
                conn.close()

                messagebox.showinfo("Delete","Successfully deleted student details",parent=self.root)

            except Exception as es:
                messagebox.showerror("Error",f"Due To {str(es)}",parent=self.root)

    #================Reset Function==================

    def reset_data(self):

        self.var_dep.set("Select Department")
        self.var_course.set("Select course")
        self.var_year.set("Select Year")
        self.var_sems.set("Select Semester")
        self.var_Id.set("")
        self.var_name.set("")
        self.var_div.set("A")
        self.var_gender.set("Male")
        self.var_dob.set("")
        self.var_reg.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")
        self.var_db_id.set("")

        try:
            self.student_table.selection_remove(self.student_table.selection())
        except:
            pass

        messagebox.showinfo("Reset","Student details have been reset successfully!",parent=self.root)

    #===============Generate data set or Take photo samples==================

    def generate_dataset(self):

        if self.var_name.get() == "" or self.var_Id.get() == "":
            messagebox.showerror("Error","Name and Student ID are required",parent=self.root)
            return

        elif self.var_db_id.get() == "":
            messagebox.showerror("Error","Please select a student record from the table first",parent=self.root)
            return

        else:
            face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades +"haarcascade_frontalface_default.xml")

            cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

            if not cap.isOpened():
                messagebox.showerror("Error","Webcam is not opening",parent=self.root)
                return

            img_id = 0
            student_id = self.var_db_id.get()
            os.makedirs("data", exist_ok=True)

            try:
                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break
                    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)

                    faces = face_classifier.detectMultiScale(gray,scaleFactor=1.2,minNeighbors=8,minSize=(100, 100))

                    # Select only the largest detected face
                    if len(faces) == 1:

                        x, y, w, h = max(faces,key=lambda rect: rect[2] * rect[3])

                        if img_id < 100:
                            img_id += 1
                            face = gray[y:y+h, x:x+w]
                            cv2.imwrite(f"data/user.{student_id}.{img_id}.jpg",face)

                        cv2.rectangle(frame,(x, y),(x+w, y+h),(255, 0, 0),2)

                        cv2.putText(frame,f"Samples: {img_id}/100",(x, y-10),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0, 255, 0),2)

                    cv2.imshow("Taking Photo Samples",frame)

                    if cv2.waitKey(1) == 27 or img_id >= 100:
                        break

            finally:
                cap.release()
                cv2.destroyAllWindows()

            messagebox.showinfo("Success",f"{img_id} face samples captured successfully!",parent=self.root)


#================Main Program================

if __name__ == "__main__":

    root = Tk()
    obj = Student(root)
    root.mainloop()
