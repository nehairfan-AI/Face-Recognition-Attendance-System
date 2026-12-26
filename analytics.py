from tkinter import *
from tkinter import ttk, messagebox, filedialog
import mysql.connector
import csv
import os
from datetime import datetime

class Analytics:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Attendance Analytics")
        self.csv_file = os.path.abspath("Neha.csv")
        self.report_data = []

        #========== Title ==========
        Label(self.root, text="ATTENDANCE ANALYTICS", font=("times new roman", 30, "bold"), bg="darkblue", fg="white").pack(fill=X)

        #========== Analytics Labels ==========
        self.total_lbl = Label(self.root, text="Total Students: 0", font=("Arial", 18, "bold"), fg="darkblue")
        self.total_lbl.place(x=80, y=110)

        self.present_lbl = Label(self.root, text="Present Today: 0", font=("Arial", 18, "bold"), fg="green")
        self.present_lbl.place(x=430, y=110)

        self.absent_lbl = Label(self.root, text="Absent Today: 0", font=("Arial", 18, "bold"), fg="red")
        self.absent_lbl.place(x=800, y=110)

        self.percent_lbl = Label(self.root, text="Attendance: 0%", font=("Arial", 18, "bold"), fg="darkgreen")
        self.percent_lbl.place(x=1150, y=110)

        #========== Report Title ==========
        Label(self.root, text="DAILY STUDENT ATTENDANCE REPORT", font=("Arial", 20, "bold"), fg="darkblue").place(x=470, y=200)

        #========== Attendance Table ==========
        table_frame = Frame(self.root)
        table_frame.place(x=80, y=260, width=1370, height=400)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.attendance_table = ttk.Treeview(
            table_frame,
            columns=("id", "reg", "name", "present", "absent", "percentage"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)

        #========== Table Headings ==========
        self.attendance_table.heading("id", text="Student ID")
        self.attendance_table.heading("reg", text="Registration No")
        self.attendance_table.heading("name", text="Name")
        self.attendance_table.heading("present", text="Present")
        self.attendance_table.heading("absent", text="Absent")
        self.attendance_table.heading("percentage", text="Attendance %")
        self.attendance_table["show"] = "headings"

        for col in ("id", "reg", "name", "present", "absent", "percentage"):
            self.attendance_table.column(col, width=180, anchor=CENTER)

        self.attendance_table.pack(fill=BOTH, expand=1)

        #========== Buttons ==========
        Button(self.root, text="Refresh Analytics", command=self.load_analytics, font=("Arial", 14, "bold"), bg="darkblue", fg="white", cursor="hand2").place(x=500, y=700, width=220, height=40)

        Button(self.root, text="Export CSV", command=self.export_csv, font=("Arial", 14, "bold"), bg="darkgreen", fg="white", cursor="hand2").place(x=800, y=700, width=220, height=40)

        self.load_analytics()

    #========== Load Analytics ==========
    def load_analytics(self):
        conn = None
        cursor = None

        try:
            # Connect to MySQL
            conn = mysql.connector.connect(
                host="localhost",
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database="face_attendance"
            )

            cursor = conn.cursor()
            cursor.execute("SELECT roll_no, registration_no, name FROM student")
            students = cursor.fetchall()

            today = datetime.now().strftime("%d/%m/%Y")
            present_students = set()

            # Read today's attendance from CSV
            if os.path.exists(self.csv_file):
                with open(self.csv_file, "r", newline="") as f:
                    reader = csv.reader(f)

                    for row in reader:
                        if len(row) >= 7:
                            reg_no = row[1].strip()
                            date = row[5].strip()
                            status = row[6].strip().lower()

                            if date == today and status == "present":
                                present_students.add(reg_no)

            # Calculate total students
            total = len(students)
            present = 0

            for student in students:
                reg_no = str(student[1]).strip()

                if reg_no in present_students:
                    present += 1

            # Calculate absent and percentage
            absent = total - present
            percentage = (present / total * 100) if total > 0 else 0

            # Update analytics labels
            self.total_lbl.config(text=f"Total Students: {total}")
            self.present_lbl.config(text=f"Present Today: {present}")
            self.absent_lbl.config(text=f"Absent Today: {absent}")
            self.percent_lbl.config(text=f"Attendance: {percentage:.2f}%")

            # Clear old table records
            for item in self.attendance_table.get_children():
                self.attendance_table.delete(item)

            self.report_data = []

            # Display student-wise report
            for student in students:
                sid, reg_no, name = student

                if str(reg_no).strip() in present_students:
                    p = 1
                    a = 0
                    percent = 100
                else:
                    p = 0
                    a = 1
                    percent = 0

                row = [sid, reg_no, name, p, a, f"{percent:.2f}%"]

                self.attendance_table.insert("", END, values=row)
                self.report_data.append(row)

        except Exception as e:
            messagebox.showerror("Analytics Error", str(e))

        finally:
            if cursor:
                cursor.close()

            if conn and conn.is_connected():
                conn.close()

    #========== Export Analytics CSV ==========
    def export_csv(self):
        if not self.report_data:
            messagebox.showerror("Error", "No analytics data available")
            return

        try:
            file = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=(("CSV File", "*.csv"),),
                title="Save Analytics Report"
            )

            if file:
                with open(file, "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["Student ID", "Registration No", "Name", "Present", "Absent", "Attendance %"])
                    writer.writerows(self.report_data)

                messagebox.showinfo("Success", "Analytics report exported successfully")

        except Exception as e:
            messagebox.showerror("Export Error", str(e))

#========== Main Function ==========
if __name__ == "__main__":
    root = Tk()
    obj = Analytics(root)
    root.mainloop()