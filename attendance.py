from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog

mydata = []

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # =============== Text Variables =================
        self.var_atten_id = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dep = StringVar()
        self.var_atten_time = StringVar()
        self.var_atten_date = StringVar()
        self.var_atten_attendance = StringVar()

        # =============== Top image =================
        img1 = Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image/attendance top image.jpg")
        img1 = img1.resize((1535, 230), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=0, y=0, width=1536, height=230)

        # =============== Background Image =================
        img2 = Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Background.jpg")
        img2 = img2.resize((1539, 585), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        bg_img = Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=210, width=1539, height=585)

        # =============== Title =================
        tittle_lbl = Label(bg_img, text="STUDENT ATTENDANCE MANAGEMENT SYSTEM",
        font=("Georgia", 35, "bold"), bg="white", fg="blue")
        tittle_lbl.place(x=0, y=3, width=1533, height=45)

        # =============== Main frame (Background) =================
        main_frame = Frame(bg_img, bd=2)
        main_frame.place(x=22, y=53, width=1490, height=522)

        # ================= Left Label Frame =================
        Left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE,
        text="Student Attendance Details", font=("times new roman", 14, "bold"))
        Left_frame.place(x=20, y=10, width=705, height=500)

        left_inside_frame = Frame(Left_frame, bd=2, relief=RIDGE, bg="white")
        left_inside_frame.place(x=5, y=0, width=690, height=468)

               #=========Left lable image===========
        img_left=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\stu det left pic1.jpg")
        img_left=img_left.resize((694,170),Image.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(Left_frame , image=self.photoimg_left)
        f_lbl.place(x=5, y=0, width=690, height=170)

        left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=5,y=0,width=690,height=468)

        #====================Lables and Entry=================
        # Student id (Left)
        roll_label = Label(left_inside_frame, text="Student Id:", font=("times new roman", 14, "bold"), bg="white")
        roll_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)

        atten_roll = ttk.Entry(left_inside_frame, width=22,textvariable=self.var_atten_roll, font=("times new roman", 13, "bold"))
        atten_roll.grid(row=0, column=1, padx=5, pady=5, sticky=W)

        # Roll no. (Right)
        name_label = Label(left_inside_frame, text="Roll No.:", font=("times new roman", 14, "bold"), bg="white")
        name_label.grid(row=0, column=2, padx=18, pady=5, sticky=W)

        atten_name = ttk.Entry(left_inside_frame, width=22,textvariable=self.var_atten_roll, font=("times new roman", 13, "bold"))
        atten_name.grid(row=0, column=3, padx=0, pady=5, sticky=W)

        # Name (Left)
        year_label = Label(left_inside_frame, text="Name:", font=("times new roman", 14, "bold"), bg="white")
        year_label.grid(row=1, column=0, padx=10, pady=5, sticky=W)

        atten_year = ttk.Entry(left_inside_frame, width=22,textvariable=self.var_atten_name, font=("times new roman", 13, "bold"))
        atten_year.grid(row=1, column=1, padx=5, pady=5, sticky=W)
        
        # Department (Right)
        dep_label = Label(left_inside_frame, text="Department:", font=("times new roman", 14, "bold"), bg="white")
        dep_label.grid(row=1, column=2, padx=18, pady=5, sticky=W)

        atten_dep = ttk.Entry(left_inside_frame, width=22,textvariable=self.var_atten_dep, font=("times new roman", 13, "bold"))
        atten_dep.grid(row=1, column=3, padx=0, pady=5, sticky=W)

        #Time (Left)
        time_label = Label(left_inside_frame, text="Time:", font=("times new roman", 14, "bold"), bg="white")
        time_label.grid(row=2, column=0, padx=10, pady=5, sticky=W)

        atten_time = ttk.Entry(left_inside_frame, width=22,textvariable=self.var_atten_time, font=("times new roman", 13, "bold"))
        atten_time.grid(row=2, column=1, padx=5, pady=5, sticky=W)

        # Date (Right)
        date_label = Label(left_inside_frame, text="Date:", font=("times new roman", 14, "bold"), bg="white")
        date_label.grid(row=2, column=2, padx=18, pady=5, sticky=W)

        atten_date = ttk.Entry(left_inside_frame, width=22,textvariable=self.var_atten_date, font=("times new roman", 13, "bold"))
        atten_date.grid(row=2, column=3, padx=0, pady=5, sticky=W)

        # Attendance Status (Label + Combobox center aligned)
        status_frame = Frame(left_inside_frame, bg="white")  # Temporary frame to center align
        status_frame.grid(row=3, column=0, columnspan=4, pady=(0,5))  # row=3, center horizontally

        status_label = Label(status_frame, text="Attendence Status:", font=("times new roman", 14, "bold"), bg="white")
        status_label.pack(side=LEFT, padx=5)

        self.atten = ttk.Combobox(status_frame, font=("times new roman", 12, "bold"), width=20,textvariable=self.var_atten_attendance, state="readonly")
        self.atten["values"] = ("Status", "Present", "Absent")
        self.atten.current(0)
        self.atten.pack(side=LEFT, padx=5)

         # ===============================Left Table Sql Data View==========================
        table_frame = Frame(left_inside_frame,bd=2,bg="white",relief=RIDGE)
        table_frame.place(x=8,y=145,width=670,height=266)

        #==============Scroll Bar=============
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.AttendanceReportTable_left=ttk.Treeview(table_frame,columns=("id","roll","name","dep","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.AttendanceReportTable_left.xview)
        scroll_y.config(command=self.AttendanceReportTable_left.yview)

        self.AttendanceReportTable_left.heading("id",text="Student Id")
        self.AttendanceReportTable_left.heading("roll",text="Roll")
        self.AttendanceReportTable_left.heading("name",text="Name")
        self.AttendanceReportTable_left.heading("dep",text="Department")
        self.AttendanceReportTable_left.heading("time",text="Time")
        self.AttendanceReportTable_left.heading("date",text="Date")
        self.AttendanceReportTable_left.heading("attendance",text="Attendance")

        self.AttendanceReportTable_left["show"]="headings"
        
        # isko maine isiliye hata diya kyuki isme width kam ho ja rhi thi agar ham isko nhi rakhte h to hamri width normal rhegi
        self.AttendanceReportTable_left.column("id",width=150)
        self.AttendanceReportTable_left.column("roll",width=150)
        self.AttendanceReportTable_left.column("name",width=150)
        self.AttendanceReportTable_left.column("dep",width=150)
        self.AttendanceReportTable_left.column("time",width=150)
        self.AttendanceReportTable_left.column("date",width=150)
        self.AttendanceReportTable_left.column("attendance",width=150)

        self.AttendanceReportTable_left.pack(fill=BOTH,expand=1)

        self.AttendanceReportTable_left.bind("<ButtonRelease>",self.get_cursor_left)

         # buttons frame
        btn_frame=Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=10,y=415,width=664, height=41)

        # import button
        save_btn=Button(btn_frame,text="Import CSV",command=self.importCsv,width=14,height=0,font=("times new roman", 14, "bold"),bg="green")
        save_btn.grid(row=0,column=0,padx=1, pady=0)

        # Export button
        update_btn=Button(btn_frame,text="Export CSV",command=self.exportCsv, width=14,height=0,font=("times new roman", 14, "bold"),bg="lightgreen")
        update_btn.grid(row=0,column=1,padx=1, pady=0)

        # update button
        delete_btn=Button(btn_frame,text="Update",command=self.update_data,width=14,height=0,font=("times new roman", 14, "bold"),bg="red")
        delete_btn.grid(row=0,column=2,padx=1, pady=0)

        # reset button
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=14,height=0,font=("times new roman", 14, "bold"),bg="orange")
        reset_btn.grid(row=0,column=3,padx=1, pady=0)

                # Right lable frame
        Right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance Details", font=("times new roman", 14, "bold"))
        Right_frame.place(x=740, y=10, width=724, height=500)

 # ===============================Right Table Sql Data View==========================
        table_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=10,y=50,width=704, height=417)

        #==============Scroll Bar=============
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.AttendanceReportTable=ttk.Treeview(table_frame,columns=("id","roll","name","dep","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id",text="Student Id")
        self.AttendanceReportTable.heading("roll",text="Roll")
        self.AttendanceReportTable.heading("name",text="Name")
        self.AttendanceReportTable.heading("dep",text="Department")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendance",text="Attendance")

        self.AttendanceReportTable["show"]="headings"
        
        # isko maine isiliye hata diya kyuki isme width kam ho ja rhi thi agar ham isko nhi rakhte h to hamri width normal rhegi
        self.AttendanceReportTable.column("id",width=150)
        self.AttendanceReportTable.column("roll",width=150)
        self.AttendanceReportTable.column("name",width=150)
        self.AttendanceReportTable.column("dep",width=150)
        self.AttendanceReportTable.column("time",width=150)
        self.AttendanceReportTable.column("date",width=150)
        self.AttendanceReportTable.column("attendance",width=150)

        self.AttendanceReportTable.pack(fill=BOTH,expand=1)

        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor_right)
        self.fetch_data()

        # ================= Right Buttons =================
          #Update button
        Button(Right_frame, text="Update", command=self.update_data, width=14,
        font=("times new roman", 14, "bold"), fg="Black", bg="Green").grid(row=0, column=0, padx=135, pady=3, sticky=W)
          #Delete button
        Button(Right_frame, text="Delete", command=self.delete_data, width=14,
        font=("times new roman", 14, "bold"), fg="Black", bg="Red").grid(row=0, column=1, padx=10, pady=3, sticky=W)

    

     # ===============================update function for mysql database=================
    def update_data(self):
       if self.var_atten_id.get()=="" or self.var_atten_roll.get()=="" or self.var_atten_name.get()=="" or self.var_atten_time.get()=="" or self.var_atten_date.get()=="" or self.var_atten_attendance.get()=="Status":
        messagebox.showerror("Error","Please Fill All Fields are Required!",parent=self.root)
       else:
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Navneet1234@@", database="face_recognizer")
            my_cursor = conn.cursor()

            # Check if record exists in DB
            my_cursor.execute("SELECT * FROM stdattendance WHERE std_id=%s", (self.var_atten_id.get(),))
            row = my_cursor.fetchone()

            if row:  # Record exists → UPDATE
                Update = messagebox.askyesno("Update","Do you want to Update this Student Attendance!",parent=self.root)
                if Update > 0:
                    my_cursor.execute("""
                        UPDATE stdattendance 
                        SET std_roll_no=%s, std_name=%s, std_dep=%s, std_time=%s, std_date=%s, std_attendance=%s 
                        WHERE std_id=%s
                    """, (
                        self.var_atten_roll.get(),
                        self.var_atten_name.get(),
                        self.var_atten_dep.get(),
                        self.var_atten_time.get(),
                        self.var_atten_date.get(),
                        self.var_atten_attendance.get(),
                        self.var_atten_id.get()
                    ))
                    conn.commit()
                    messagebox.showinfo("Success","Successfully Updated!",parent=self.root)
            else:  # Record does not exist → INSERT
                my_cursor.execute("""
                    INSERT INTO stdattendance(std_id,std_roll_no,std_name,std_dep,std_time,std_date,std_attendance)
                    VALUES(%s,%s,%s,%s,%s,%s,%s)
                """, (
                    self.var_atten_id.get(),
                    self.var_atten_roll.get(),
                    self.var_atten_name.get(),
                    self.var_atten_dep.get(),
                    self.var_atten_time.get(),
                    self.var_atten_date.get(),
                    self.var_atten_attendance.get()
                ))
                conn.commit()
                messagebox.showinfo("Success","All Records are Saved in Database!",parent=self.root)

            self.fetch_data()  # Refresh right table
            conn.close()

        except Exception as es:
            messagebox.showerror("Error",f"Due to: {str(es)}",parent=self.root)


    # ================= Delete Data =================
    def delete_data(self):
        if self.var_atten_id.get() == "":
            messagebox.showerror("Error", "Student Id Required!", parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Delete", "Do you want to Delete?", parent=self.root)
                if delete > 0:
                  conn = mysql.connector.connect(host="localhost", username="root", password="Navneet1234@@", database="face_recognizer")
                  my_cursor = conn.cursor()
                  sql = "DELETE FROM stdattendance WHERE std_id=%s"
                  val = (self.var_atten_id.get(),)
                  my_cursor.execute(sql, val)
                else:
                  if not delete:
                      return  
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Deleted", "Successfully Deleted!", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    # ===========================fatch data form mysql attendance===========

    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="Navneet1234@@", database="face_recognizer")
        my_cursor = conn.cursor()

        my_cursor.execute("select * from stdattendance")
        data=my_cursor.fetchall()

        if len(data)!= 0:
            self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
            for i in data:
                self.AttendanceReportTable.insert("",END,values=i)
            conn.commit()
        conn.close()        

    # ================= Reset Data =================
    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("Status")

    # ================= CSV Import/ Fetch data import data =================
    def fetchData(self, rows):
        global mydata
        mydata = rows
        self.AttendanceReportTable_left.delete(*self.AttendanceReportTable_left.get_children())
        for i in rows:
            self.AttendanceReportTable_left.insert("", END, values=i)

    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV",filetypes=(("CSV file", "*.csv"), ("All file", "*.*")), parent=self.root)
        # if fln:
        with open(fln) as myfile:
                csvread = csv.reader(myfile, delimiter=",")
                for i in csvread:
                    mydata.append(i)
        self.fetchData(mydata)

    # ================= CSV Export =================
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No Data Found to Export", parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV",
            filetypes=(("CSV file", "*.csv"), ("All file", "*.*")), parent=self.root)
            if fln:
                with open(fln, mode="w", newline="") as myfile:
                    exp_write = csv.writer(myfile, delimiter=",")
                    for i in mydata:
                        exp_write.writerow(i)
                messagebox.showinfo("Data Export", "Your data exported to " + os.path.basename(fln) + " Successfully")
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

     # ================= Left Table Cursor =================
    def get_cursor_left(self, event=""):
        cursor_row = self.AttendanceReportTable_left.focus()
        content = self.AttendanceReportTable_left.item(cursor_row)
        rows = content.get('values')
        if rows:
            self.var_atten_id.set(rows[0])
            self.var_atten_roll.set(rows[1])
            self.var_atten_name.set(rows[2])
            self.var_atten_dep.set(rows[3])
            self.var_atten_time.set(rows[4])
            self.var_atten_date.set(rows[5])
            self.var_atten_attendance.set(rows[6])        

     # ================= Right Table Cursor =================
    def get_cursor_right(self, event=""):
        cursor_row = self.AttendanceReportTable.focus()
        content = self.AttendanceReportTable.item(cursor_row)
        rows = content.get('values')
        if rows:
            self.var_atten_id.set(rows[0])
            self.var_atten_roll.set(rows[1])
            self.var_atten_name.set(rows[2])
            self.var_atten_dep.set(rows[3])
            self.var_atten_time.set(rows[4])
            self.var_atten_date.set(rows[5])
            self.var_atten_attendance.set(rows[6])        



        #=========================================Update CSV============================

    # export upadte
    def action(self):
        if self.var_atten_id.get()=="" or self.var_atten_roll.get=="" or self.var_atten_name.get()=="" or self.var_atten_time.get()=="" or self.var_atten_date.get()=="" or self.var_atten_attendance.get()=="Status":
            messagebox.showerror("Error","Please Fill All Fields are Required!",parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Navneet1234@@", database="face_recognizer")
                my_cursor = conn.cursor()
                my_cursor.execute("insert into stdattendance values(%s,%s,%s,%s,%s,%s,%s)",(
                self.var_atten_id.get(),
                self.var_atten_roll.get(),
                self.var_atten_name.get(),
                self.var_atten_dep.get(),
                self.var_atten_time.get(),
                self.var_atten_date.get(),
                self.var_atten_attendance.get()
                ))

                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","All Records are Saved in Database!",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due to: {str(es)}",parent=self.root)        


if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
