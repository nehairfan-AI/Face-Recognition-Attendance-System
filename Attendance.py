
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk, ImageOps, ImageEnhance, ImageFilter
from tkinter import messagebox, filedialog
import mysql.connector
import cv2
import os
import csv
from datetime import datetime

#=============== Global list to store attendance records========
mydata = []

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

   #=========Variables to store attendance information==============
        self.var_attendance_Id = StringVar()
        self.var_attendance_Reg_no = StringVar()
        self.var_attendance_Name = StringVar()
        self.var_attendance_Department = StringVar()
        self.var_attendance_Time = StringVar()
        self.var_attendance_Date = StringVar()
        self.var_attendance_Attendance = StringVar()
        self.showing_daily_status = False

    #=======================Load and display top attendance image============
        img_top = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\attendenee.png")
        img_top = img_top.resize((1510, 200), Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=8, y=0, width=1510, height=200)

    #=====================Main title of attendance management system===========
        title_lbl = Label(self.root, text="ATTENDANCE MANAGEMENT SYSTEM", font=("times new roman", 30, "bold"), bg="darkblue", fg="white")
        title_lbl.place(x=0, y=160, width=1530, height=50)

    #================Create main frame=================
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=20, y=2300, width=1480, height=550)

    #=================Left frame for student attendance details============
        left_frame = LabelFrame(self.root, bd=2, bg="white", relief=RIDGE, text="Student Attendance Details", font=("times new roman", 12, "bold"))
        left_frame.place(x=10, y=220, width=730, height=550)

    #===============Load and display student details image=============
        img_left = Image.open(r"C:\Users\DELL\Desktop\Face recognition system\Collage_image\detail of attendence.png")
        img_left = img_left.resize((700, 200), Image.Resampling.LANCZOS)
        self.photoleft_frame = ImageTk.PhotoImage(img_left)
        f_lbl = Label(self.root, image=self.photoleft_frame)
        f_lbl.place(x=16, y=240, width=710, height=185)

    #=============== Create inner frame for attendance input fields===========
        left_inside_frame = LabelFrame(left_frame, bd=2, bg="white", relief=RIDGE)
        left_inside_frame.place(x=3, y=190, width=710, height=300)

        # Attendance ID field
        AttendanceId_label = Label(left_inside_frame, text="Attendance ID:", font=("times new roman", 13, "bold"), bg="white")
        AttendanceId_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)
        AttendanceId_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attendance_Id, font=("times new roman", 13, "bold"))
        AttendanceId_entry.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        # Student name field
        name_label = Label(left_inside_frame, text="Name:", font=("times new roman", 13, "bold"), bg="white")
        name_label.grid(row=1, column=0)
        name_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attendance_Name, font=("times new roman", 13, "bold"))
        name_entry.grid(row=1, column=1, pady=8)

        # Registration number field
        reg_label = Label(left_inside_frame, text="Reg_no:", font=("times new roman", 13, "bold"), bg="white")
        reg_label.grid(row=0, column=2)
        reg_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attendance_Reg_no, font=("times new roman", 13, "bold"))
        reg_entry.grid(row=0, column=3, pady=8)

        # Department field
        dep_label = Label(left_inside_frame, text="Department:", font=("times new roman", 13, "bold"), bg="white")
        dep_label.grid(row=1, column=2)
        dep_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attendance_Department, font=("times new roman", 13, "bold"))
        dep_entry.grid(row=1, column=3, pady=8)

        # Attendance time field
        time_label = Label(left_inside_frame, text="Time:", font=("times new roman", 13, "bold"), bg="white")
        time_label.grid(row=2, column=0)
        time_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attendance_Time, font=("times new roman", 13, "bold"))
        time_entry.grid(row=2, column=1, pady=8)

        # Attendance date field
        date_label = Label(left_inside_frame, text="Date:", font=("times new roman", 13, "bold"), bg="white")
        date_label.grid(row=2, column=2)
        date_entry = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_attendance_Date, font=("times new roman", 13, "bold"))
        date_entry.grid(row=2, column=3, pady=8)

        # Attendance status selection
        attendance_label = Label(left_inside_frame, text="Attendance Status:", font=("times new roman", 13, "bold"), bg="white")
        attendance_label.grid(row=3, column=0)
        self.attendance_status = ttk.Combobox(left_inside_frame, width=18, textvariable=self.var_attendance_Attendance, font=("times new roman", 13, "bold"), state="readonly")
        self.attendance_status["values"] = ("Status", "Present", "Absent")
        self.attendance_status.grid(row=3, column=1, pady=8)
        self.attendance_status.current(0)

        # Frame for attendance buttons
        btn_frame = Frame(left_inside_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=0, y=260, width=715, height=40)

        # Import attendance data from CSV file
        import_btn = Button(btn_frame, text="Import csv", command=self.importCsv, width=17, font=("time new roman", 13, "bold"), bg="dark blue", fg="white")
        import_btn.grid(row=0, column=0)

        # Export attendance data to CSV file
        export_btn = Button(btn_frame, text="Export csv", command=self.exportCsv, width=17, font=("time new roman", 13, "bold"), bg="dark blue", fg="white")
        export_btn.grid(row=0, column=1)

        # Update selected attendance record
        update_btn = Button(btn_frame, text="Update", command=self.update, width=17, font=("time new roman", 13, "bold"), bg="dark blue", fg="white")
        update_btn.grid(row=0, column=2)

        # Clear all input fields
        reset_btn = Button(btn_frame, text="Reset", command=self.reset, width=17, font=("time new roman", 13, "bold"), bg="dark blue", fg="white")
        reset_btn.grid(row=0, column=3)

        # Display today's present and absent students
        today_btn = Button(btn_frame, text="Today's Status", command=self.show_today_status, width=17, font=("time new roman", 13, "bold"), bg="dark green", fg="white")
        today_btn.grid(row=0, column=4)

        # Right frame for attendance records table
        right_frame = LabelFrame(self.root, bd=2, bg="white", relief=RIDGE, text="Attendance Details", font=("times new roman", 13, "bold"))
        right_frame.place(x=750, y=220, width=750, height=550)

    #===========Inner frame for attendance table=============
        right_inside_frame = LabelFrame(right_frame, bd=2, bg="white", relief=RIDGE)
        right_inside_frame.place(x=5, y=5, width=730, height=500)

        # Create horizontal and vertical scrollbars
        scroll_x = ttk.Scrollbar(right_inside_frame, orient=HORIZONTAL)
        scroll_Y = ttk.Scrollbar(right_inside_frame, orient=VERTICAL)

        # Create attendance table with columns
        self.AttendanceReportTable = ttk.Treeview(right_inside_frame, column=("Id", "Reg_no", "Name", "Department", "Time", "Date", "Attendance"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_Y.set)

        # Configure scrollbars
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_Y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_Y.config(command=self.AttendanceReportTable.yview)

        # Set table column headings
        self.AttendanceReportTable.heading("Id", text="Attendance Id")
        self.AttendanceReportTable.heading("Reg_no", text="Reg no")
        self.AttendanceReportTable.heading("Name", text="Name")
        self.AttendanceReportTable.heading("Department", text="Department")
        self.AttendanceReportTable.heading("Time", text="Time")
        self.AttendanceReportTable.heading("Date", text="Date")
        self.AttendanceReportTable.heading("Attendance", text="Attendance")

        # Display only column headings
        self.AttendanceReportTable["show"] = "headings"

        # Set table column widths
        self.AttendanceReportTable.column("Id", width=110)
        self.AttendanceReportTable.column("Reg_no", width=110)
        self.AttendanceReportTable.column("Name", width=110)
        self.AttendanceReportTable.column("Department", width=110)
        self.AttendanceReportTable.column("Time", width=110)
        self.AttendanceReportTable.column("Date", width=110)
        self.AttendanceReportTable.column("Attendance", width=110)

        # Display attendance table
        self.AttendanceReportTable.pack(fill=BOTH, expand=1)

        # Select a table record to display its details
        self.AttendanceReportTable.bind("<ButtonRelease>", self.get_cursor)

        # Automatically refresh attendance table every second
        self.root.after(1000, self.auto_refresh_attendance)

    # Function to display records in attendance table
    def fetchData(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("", END, values=i)

    # Function to automatically refresh attendance records from CSV
    def auto_refresh_attendance(self):
        global mydata
        try:
            if not self.showing_daily_status and os.path.exists("Neha.csv"):
                with open("Neha.csv", "r", newline="") as f:
                    csvread = csv.reader(f)
                    new_data = list(csvread)

                # Update table only when new data is available
                if new_data != mydata:
                    mydata = new_data.copy()
                    self.fetchData(mydata)

        except Exception as e:
            print("Attendance Refresh Error:", e)

        # Run this function again after one second
        self.root.after(1000, self.auto_refresh_attendance)

    # Function to show today's attendance status
    def show_today_status(self):
        global mydata
        today = datetime.now().strftime("%d/%m/%Y")
        conn = None
        cursor = None

        try:
            # Connect to MySQL database
            conn = mysql.connector.connect(
                host="localhost",
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database="face_attendance"
            )
            cursor = conn.cursor()

            # Get all registered students from database
            cursor.execute("SELECT roll_no, registration_no, name, department FROM student")
            students = cursor.fetchall()

            present_students = {}

            # Read today's present students from CSV file
            if os.path.exists("Neha.csv"):
                with open("Neha.csv", "r", newline="") as f:
                    csvread = csv.reader(f)
                    for row in csvread:
                        if len(row) >= 7 and row[5] == today and row[6].strip().lower() == "present":
                            present_students[str(row[1]).strip()] = row

            rows = []

            # Check attendance of every registered student
            for student in students:
                roll_no, reg_no, name, department = student
                reg_key = str(reg_no).strip()

                # Mark student present if found in today's CSV records
                if reg_key in present_students:
                    record = present_students[reg_key]
                    rows.append([record[0], record[1], record[2], record[3], record[4], today, "Present"])

                # Otherwise mark student absent
                else:
                    rows.append([roll_no, reg_no, name, department, "-", today, "Absent"])

            # Update table with today's attendance
            mydata = rows.copy()
            self.showing_daily_status = True
            self.fetchData(rows)

        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self.root)

        finally:
            # Close database connection
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    # Function to import attendance data from CSV
    def importCsv(self):
        global mydata
        fin = filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV file", "*.csv"), ("All file", "*.*")),parent=self.root)

        if fin:
            try:
                # Read selected CSV file
                with open(fin, newline="") as myfile:
                    csvread = csv.reader(myfile, delimiter=",")
                    mydata = list(csvread)

                self.showing_daily_status = False
                self.fetchData(mydata)

            except Exception as e:
                messagebox.showerror("Error", str(e), parent=self.root)

    # Function to export attendance data to CSV
    def exportCsv(self):
        if len(mydata) < 1:
            messagebox.showerror("No Data", "No Data found to export", parent=self.root)
            return

        try:
            # Ask user where to save CSV file
            fin = filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Save CSV",filetypes=(("CSV file", "*.csv"), ("All file", "*.*")),parent=self.root)

            if fin:
                # Write attendance records into CSV file
                with open(fin, mode="w", newline="") as myfile:
                    exp_write = csv.writer(myfile, delimiter=",")
                    for i in mydata:
                        exp_write.writerow(i)

                messagebox.showinfo("Data Export", "Your Data exported to " + os.path.basename(fin) + " Successfully", parent=self.root)

        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    # Function to get selected record from table
    def get_cursor(self, event=""):
        cursor_row = self.AttendanceReportTable.focus()
        content = self.AttendanceReportTable.item(cursor_row)
        rows = content["values"]

        # Fill input fields with selected record details
        if rows:
            self.var_attendance_Id.set(rows[0])
            self.var_attendance_Reg_no.set(rows[1])
            self.var_attendance_Name.set(rows[2])
            self.var_attendance_Department.set(rows[3])
            self.var_attendance_Time.set(rows[4])
            self.var_attendance_Date.set(rows[5])
            self.var_attendance_Attendance.set(rows[6])

    # Function to clear all attendance fields
    def reset(self):
        self.var_attendance_Id.set("")
        self.var_attendance_Reg_no.set("")
        self.var_attendance_Name.set("")
        self.var_attendance_Department.set("")
        self.var_attendance_Time.set("")
        self.var_attendance_Date.set("")
        self.var_attendance_Attendance.set("Status")

    # Function to update selected attendance record
    def update(self):
        global mydata

        # Check whether a record is selected
        if self.var_attendance_Id.get() == "":
            messagebox.showerror("Error", "Please select a record to update", parent=self.root)
            return

        try:
            selected_id = str(self.var_attendance_Id.get())

            # Find selected record using attendance ID
            for i, row in enumerate(mydata):
                if str(row[0]) == selected_id:

                    # Replace old record with updated information
                    mydata[i] = [
                        self.var_attendance_Id.get(),
                        self.var_attendance_Reg_no.get(),
                        self.var_attendance_Name.get(),
                        self.var_attendance_Department.get(),
                        self.var_attendance_Time.get(),
                        self.var_attendance_Date.get(),
                        self.var_attendance_Attendance.get()
                    ]

                    # Refresh table after updating
                    self.fetchData(mydata)
                    messagebox.showinfo("Success", "Attendance record updated successfully", parent=self.root)
                    return

            # Show error if record does not exist
            messagebox.showerror("Error", "Record not found", parent=self.root)

        except Exception as es:
            messagebox.showerror("Error", str(es), parent=self.root)


# Main function 
if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
