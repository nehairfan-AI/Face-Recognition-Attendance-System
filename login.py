
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
import hashlib
import os

class Login:

    def __init__(self, root):

        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Login - Face Recognition System")
        self.root.configure(bg="#071D42")

        title = Label(self.root,text="FACE RECOGNITION SYSTEM",font=("times new roman", 30, "bold"),bg="#071D42",fg="white")
        title.pack(pady=80)

        login_frame = Frame(self.root,bg="white",bd=3,relief=RIDGE)
        login_frame.place(relx=0.5,rely=0.5,anchor=CENTER,width=420,height=370)

        Label(login_frame,text="LOGIN",font=("times new roman", 25, "bold"),bg="white",fg="#071D42").pack(pady=15)

        Label(login_frame,text="Username",font=("times new roman", 14, "bold"),bg="white").pack()

        self.username = Entry(login_frame,font=("times new roman", 14))
        self.username.pack(pady=5)

        Label(login_frame,text="Password",font=("times new roman", 14, "bold"),bg="white").pack()

        self.password = Entry(login_frame,font=("times new roman", 14),show="*")
        self.password.pack(pady=5)

        Button(login_frame,text="LOGIN",font=("times new roman", 14, "bold"),bg="#071D42",fg="white",cursor="hand2",command=self.login).pack(pady=12)

        Button(login_frame,text="Create New Account",font=("times new roman", 11),bg="white",fg="#071D42",bd=0,cursor="hand2",command=self.register_window).pack()

        Button(login_frame,text="Forgot Password?",font=("times new roman", 11),bg="white",fg="blue",bd=0,cursor="hand2",command=self.forgot_password_window).pack(pady=5)

    #========== Database Connection ==========

    def connect_db(self):

        return mysql.connector.connect(
            host="localhost",
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database="face_attendance"
        )

    #========== Password Hash ==========

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    #========== Login Function ==========

    def login(self):

        username = self.username.get().strip()
        password = self.password.get()

        if username == "" or password == "":
            messagebox.showerror("Error","Please enter username and password!")
            return

        conn = None
        cursor = None

        try:

            conn = self.connect_db()
            cursor = conn.cursor()
            password_hash = self.hash_password(password)

            cursor.execute("SELECT id FROM login WHERE username=%s AND password_hash=%s",(username, password_hash))
            result = cursor.fetchone()

            if result:

                messagebox.showinfo("Success","Login Successful!")

                for widget in self.root.winfo_children():
                    widget.destroy()

                from main import Face_Recognition_System
                Face_Recognition_System(self.root)

            else:
                messagebox.showerror("Error","Invalid Username or Password!")

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error",str(err))

        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    #========== Registration Window ==========

    def register_window(self):

        self.reg_window = Toplevel(self.root)
        self.reg_window.title("Create New Account")
        self.reg_window.geometry("500x650")
        self.reg_window.configure(bg="white")
        self.reg_window.resizable(False, False)

        Label(self.reg_window,text="CREATE NEW ACCOUNT",font=("times new roman", 22, "bold"),bg="white",fg="#071D42").pack(pady=20)

        form = Frame(self.reg_window, bg="white")
        form.pack(pady=5)

        Label(form, text="Username", font=("Arial", 12),bg="white").grid(row=0, column=0, sticky="w", pady=8)

        username_entry = Entry(form, font=("Arial", 12), width=25)
        username_entry.grid(row=0, column=1, pady=8)

        Label(form, text="Email", font=("Arial", 12),bg="white").grid(row=1, column=0, sticky="w", pady=8)

        email_entry = Entry(form, font=("Arial", 12), width=25)
        email_entry.grid(row=1, column=1, pady=8)

        Label(form, text="Password", font=("Arial", 12),bg="white").grid(row=2, column=0, sticky="w", pady=8)

        password_entry = Entry(form, font=("Arial", 12),width=25, show="*")
        password_entry.grid(row=2, column=1, pady=8)

        Label(form, text="Confirm Password", font=("Arial", 12),bg="white").grid(row=3, column=0, sticky="w", pady=8)

        confirm_entry = Entry(form, font=("Arial", 12),width=25, show="*")
        confirm_entry.grid(row=3, column=1, pady=8)

        Label(form, text="Security Question", font=("Arial", 12),bg="white").grid(row=4, column=0, sticky="w", pady=8)

        question_entry = Entry(form, font=("Arial", 12), width=25)
        question_entry.grid(row=4, column=1, pady=8)

        Label(form, text="Security Answer", font=("Arial", 12),bg="white").grid(row=5, column=0, sticky="w", pady=8)

        answer_entry = Entry(form, font=("Arial", 12),width=25, show="*")
        answer_entry.grid(row=5, column=1, pady=8)

        def register():

            username = username_entry.get().strip()
            email = email_entry.get().strip()
            password = password_entry.get()
            confirm = confirm_entry.get()
            question = question_entry.get().strip()
            answer = answer_entry.get().strip()

            if not all([username, email, password, confirm,question, answer]):

                messagebox.showerror("Error","Please fill all fields!",parent=self.reg_window)
                return

            if len(password) < 8:

                messagebox.showerror("Error","Password must be at least 8 characters!",parent=self.reg_window)
                return

            if password != confirm:

                messagebox.showerror("Error","Passwords do not match!",parent=self.reg_window)
                return

            conn = None
            cursor = None

            try:

                conn = self.connect_db()
                cursor = conn.cursor()

                password_hash = self.hash_password(password)
                answer_hash = self.hash_password(answer.lower())

                cursor.execute("""INSERT INTO login(username, password_hash, email,security_question, security_answer_hash)VALUES (%s, %s, %s, %s, %s)""",(
                        username,password_hash,email,question,answer_hash))

                conn.commit()

                messagebox.showinfo("Success","Account created successfully!",parent=self.reg_window)
                self.reg_window.destroy()

            except mysql.connector.IntegrityError:
                messagebox.showerror("Error","Username or email already exists!",parent=self.reg_window)

            except mysql.connector.Error as err:
                messagebox.showerror("Database Error",str(err),parent=self.reg_window)

            finally:
                if cursor:
                    cursor.close()
                if conn and conn.is_connected():
                    conn.close()

        Button(self.reg_window,text="REGISTER",font=("Arial", 13, "bold"),bg="#071D42",fg="white",width=20,command=register).pack(pady=25)

    #========== Forgot Password Window ==========

    def forgot_password_window(self):

        self.forgot_window = Toplevel(self.root)
        self.forgot_window.title("Forgot Password")
        self.forgot_window.geometry("500x520")
        self.forgot_window.configure(bg="white")
        self.forgot_window.resizable(False, False)

        Label(self.forgot_window,text="RESET PASSWORD",font=("times new roman", 22, "bold"),bg="white",fg="#071D42").pack(pady=20)
        form = Frame(self.forgot_window, bg="white")
        form.pack(pady=10)

        Label(form, text="Username",font=("Arial", 12), bg="white").grid(row=0, column=0, sticky="w", pady=10)

        username_entry = Entry(form, font=("Arial", 12), width=25)
        username_entry.grid(row=0, column=1, pady=10)

        question_var = StringVar()

        Label(form, text="Security Question",font=("Arial", 12), bg="white").grid(row=1, column=0, sticky="w", pady=10)

        question_label = Label(form,textvariable=question_var,font=("Arial", 10),bg="white",fg="#071D42",wraplength=220)
        question_label.grid(row=1, column=1, pady=10)

        Label(form, text="Security Answer",font=("Arial", 12), bg="white").grid(row=2, column=0, sticky="w", pady=10)

        answer_entry = Entry(form, font=("Arial", 12),width=25, show="*")
        answer_entry.grid(row=2, column=1, pady=10)

        Label(form, text="New Password",font=("Arial", 12), bg="white").grid(row=3, column=0, sticky="w", pady=10)

        new_password = Entry(form, font=("Arial", 12),width=25, show="*")
        new_password.grid(row=3, column=1, pady=10)

        Label(form, text="Confirm Password",font=("Arial", 12), bg="white").grid(row=4, column=0, sticky="w", pady=10)

        confirm_password = Entry(form, font=("Arial", 12),width=25, show="*")
        confirm_password.grid(row=4, column=1, pady=10)

        def get_question():

            username = username_entry.get().strip()

            if username == "":
                messagebox.showerror("Error","Please enter username!",parent=self.forgot_window)
                return

            conn = None
            cursor = None

            try:

                conn = self.connect_db()
                cursor = conn.cursor()

                cursor.execute("SELECT security_question FROM login WHERE username=%s",(username,))

                result = cursor.fetchone()

                if result and result[0]:
                    question_var.set(result[0])
                else:
                    question_var.set("")
                    messagebox.showerror("Error","Username not found or security question missing!",parent=self.forgot_window)

            except mysql.connector.Error as err:

                messagebox.showerror("Database Error",str(err),parent=self.forgot_window)

            finally:

                if cursor:
                    cursor.close()

                if conn and conn.is_connected():
                    conn.close()

        def reset_password():

            username = username_entry.get().strip()
            answer = answer_entry.get().strip()
            password = new_password.get()
            confirm = confirm_password.get()

            if not all([username, question_var.get(), answer, password, confirm]):

                messagebox.showerror("Error","Please fill all fields and get your security question!",parent=self.forgot_window)
                return

            if len(password) < 8:
                messagebox.showerror("Error","Password must be at least 8 characters!",parent=self.forgot_window)
                return

            if password != confirm:
                messagebox.showerror("Error","Passwords do not match!",parent=self.forgot_window)
                return

            conn = None
            cursor = None

            try:
                conn = self.connect_db()
                cursor = conn.cursor()

                cursor.execute("SELECT security_answer_hash FROM login WHERE username=%s",(username,))

                result = cursor.fetchone()

                if not result or not result[0]:
                    messagebox.showerror("Error","Account or security answer not found!",parent=self.forgot_window)
                    return

                answer_hash = self.hash_password(answer.lower())

                if answer_hash != result[0]:

                    messagebox.showerror("Error","Incorrect security answer!",parent=self.forgot_window)
                    return

                new_hash = self.hash_password(password)

                cursor.execute("UPDATE login SET password_hash=%s WHERE username=%s",(new_hash, username))

                conn.commit()

                messagebox.showinfo("Success","Password reset successfully!",parent=self.forgot_window)

                self.forgot_window.destroy()

            except mysql.connector.Error as err:

                messagebox.showerror("Database Error",str(err),parent=self.forgot_window)

            finally:

                if cursor:
                    cursor.close()

                if conn and conn.is_connected():
                    conn.close()

        Button(self.forgot_window,text="GET SECURITY QUESTION",font=("Arial", 11, "bold"),bg="#071D42",fg="white",command=get_question).pack(pady=10)

        Button(self.forgot_window,text="RESET PASSWORD",font=("Arial", 12, "bold"),bg="#071D42",fg="white",width=20,command=reset_password).pack(pady=15)
