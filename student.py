from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os

class Student:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")


        # ===========variables==========
        self.var_dep=StringVar()
        self.var_year=StringVar()
        self.var_course=StringVar()
        self.var_semester=StringVar()
        self.var_std_id=StringVar()
        self.var_roll=StringVar()
        self.var_std_name=StringVar()
        self.var_div=StringVar()
        self.var_dob=StringVar()
        self.var_gender=StringVar()
        self.var_mobile=StringVar()
        self.var_email=StringVar()
        self.var_address=StringVar()
        self.var_teacher=StringVar()
        
        

        
        
        # FIRST IMAGE
        img1=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\image top 1.jpg")
        img1=img1.resize((1535,180),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root, image=self.photoimg1)
        f_lbl.place(x=0, y=0, width=1536, height=180)

        # Bg image
        img2=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Background.jpg")
        img2=img2.resize((1539,623),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        bg_img=Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=170, width=1539, height=623)

        tittle_lbl=Label(bg_img,text="STUDENT MANAGEMENT SYSTEM",font=("Georgia",35,"bold"),bg="white",fg="blue")
        tittle_lbl.place(x=0,y=3,width=1533,height=45)

        main_frame=Frame(bg_img,bd=2)
        main_frame.place(x=22,y=53,width=1490,height=560)

        # left lable frame
        Left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details", font=("times new roman", 14, "bold"))
        Left_frame.place(x=20, y=10, width=705, height=540)

        img_left=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\stu det left pic1.jpg")
        img_left=img_left.resize((694,130),Image.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(Left_frame , image=self.photoimg_left)
        f_lbl.place(x=5, y=0, width=690, height=100)

        #current course information
        current_course_frame = LabelFrame(Left_frame, bd=2, bg="white", relief=RIDGE, text="Current Course Information", font=("times new roman", 14, "bold"))
        current_course_frame.place(x=10, y=102, width=682, height=101)


        # Department
        dep_label=Label(current_course_frame,text="Department",font=("times new roman", 14, "bold"),bg="white")
        dep_label.grid(row=0,column=0,padx=18, pady=1, sticky=W)

        dep_combo=ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman", 12, "bold"),width=20,state="read only")
        dep_combo["values"]=("Select Department","AI & ML","Aerospace","Chemical","Civil","Computer Science","Data Science","Electrical","ECE","Information Technology","Mechanical","Robotics and Automation")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=5,pady=4,sticky=W)

        # Year
        year_label=Label(current_course_frame,text="Year",font=("times new roman", 14, "bold"),bg="white")
        year_label.grid(row=0,column=2,padx=40,pady=1,sticky=W)

        year_combo=ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman", 12, "bold"),width=20,state="read only")
        year_combo["values"]=("Select Year","1st Year","2nd Year","3rd Year","4th Year")
        year_combo.current(0)
        year_combo.grid(row=0,column=3,padx=8,pady=1,sticky=W)

        #Course
        course_label=Label(current_course_frame,text="Course",font=("times new roman", 14, "bold"),bg="white")
        course_label.grid(row=1,column=0,padx=18,pady=1,sticky=W)

        course_combo=ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman", 12, "bold"),width=20,state="read only")
        course_combo["values"]=("Select Course","B.Tech","M.Tech","B.E","M.E","Ph.D","Diploma")
        course_combo.current(0)
        course_combo.grid(row=1,column=1,padx=5,pady=4,sticky=W)

        # Semester
        semester_label=Label(current_course_frame,text="Semester",font=("times new roman", 14, "bold"),bg="white")
        semester_label.grid(row=1,column=2,padx=5)

        semester_combo=ttk.Combobox(current_course_frame,textvariable=self.var_semester,font=("times new roman", 12, "bold"),width=20,state="read only")
        semester_combo["values"]=("Select Semester","First","Second","Third","Fourth","Fifth","Sixth","Seventh","Eighth")
        semester_combo.current(0)
        semester_combo.grid(row=1,column=3,padx=8,pady=1,sticky=W)


        #class student information
        class_Student_frame = LabelFrame(Left_frame, bd=2, bg="white", relief=RIDGE, text="Class Student Information", font=("times new roman", 14, "bold"))
        class_Student_frame.place(x=10, y=207, width=682, height=300)


        #Student id ok
        studentid_label=Label(class_Student_frame,text="Student Id:",font=("times new roman", 14, "bold"),bg="white")
        studentid_label.grid(row=0,column=0,padx=15,pady=0,sticky=W)

        studentid_entry=ttk.Entry(class_Student_frame,textvariable=self.var_std_id,width=18,font=("times new roman",13,"bold"))
        studentid_entry.grid(row=0,column=1,padx=5,pady=0,sticky=W)


        # Roll no. ok
        roll_no_label=Label(class_Student_frame,text="Roll No.:",font=("times new roman", 14, "bold"),bg="white")
        roll_no_label.grid(row=0,column=2,padx=15,pady=0,sticky=W)

        roll_no_entry=ttk.Entry(class_Student_frame,textvariable=self.var_roll,width=18,font=("times new roman",13,"bold"))
        roll_no_entry.grid(row=0,column=3,padx=5,pady=0,sticky=W)

        # student name ok
        studentName_label=Label(class_Student_frame,text="Student Name:",font=("times new roman", 14, "bold"),bg="white")
        studentName_label.grid(row=1,column=0,padx=15,pady=0,sticky=W)

        studentName_entry=ttk.Entry(class_Student_frame,textvariable=self.var_std_name,width=18,font=("times new roman",13,"bold"))
        studentName_entry.grid(row=1,column=1,padx=5,pady=0,sticky=W)

        #Division ok
        div_label=Label(class_Student_frame,text="Division:",font=("times new roman", 14, "bold"),bg="white")
        div_label.grid(row=1,column=2,padx=15,pady=0,sticky=W)

        div_combo=ttk.Combobox(class_Student_frame,textvariable=self.var_div,font=("times new roman", 12, "bold"),width=18,state="read only")
        div_combo["values"]=("Select Division","A","B","C","D","E","F")
        div_combo.current(0)
        div_combo.grid(row=1,column=3,padx=8,pady=1,sticky=W)


        # DOB
        dob_label=Label(class_Student_frame,text="D.O.B:",font=("times new roman", 14, "bold"),bg="white")
        dob_label.grid(row=2,column=0,padx=15,pady=0,sticky=W)

        dob_entry=ttk.Entry(class_Student_frame,textvariable=self.var_dob,width=18,font=("times new roman",13,"bold"))
        dob_entry.grid(row=2,column=1,padx=5,pady=0,sticky=W)


        # Gender
        email_label=Label(class_Student_frame,text="Gender:",font=("times new roman", 14, "bold"),bg="white")
        email_label.grid(row=2,column=2,padx=15,pady=0,sticky=W)

        
        gender_combo=ttk.Combobox(class_Student_frame,textvariable=self.var_gender,font=("times new roman", 12, "bold"),width=18,state="read only")
        gender_combo["values"]=("Select Gender","Male","Female","Other")
        gender_combo.current(0)
        gender_combo.grid(row=2,column=3,padx=8,pady=1,sticky=W)


        # Mobile number ok
         
        mobile_label=Label(class_Student_frame,text="Mobile No.:",font=("times new roman", 14, "bold"),bg="white")
        mobile_label.grid(row=3,column=0,padx=15,pady=0,sticky=W)

        mobile_entry=ttk.Entry(class_Student_frame,textvariable=self.var_mobile,width=18,font=("times new roman",13,"bold"))
        mobile_entry.grid(row=3,column=1,padx=5,pady=0,sticky=W)


        # Email id ok
         
        email_label=Label(class_Student_frame,text="Email ID:",font=("times new roman", 14, "bold"),bg="white")
        email_label.grid(row=3,column=2,padx=15,pady=0,sticky=W)

        email_entry=ttk.Entry(class_Student_frame,textvariable=self.var_email,width=18,font=("times new roman",13,"bold"))
        email_entry.grid(row=3,column=3,padx=6,pady=0,sticky=W)


        #Address ok
         
        address_label=Label(class_Student_frame,text="Address:",font=("times new roman", 14, "bold"),bg="white")
        address_label.grid(row=4,column=0,padx=15,pady=0,sticky=W)

        address_entry=ttk.Entry(class_Student_frame,textvariable=self.var_address,width=18,font=("times new roman",13,"bold"))
        address_entry.grid(row=4,column=1,padx=5,pady=0,sticky=W)


        #Teacher Name ok
         
        teacher_label=Label(class_Student_frame,text="Teacher Name:",font=("times new roman", 14, "bold"),bg="white")
        teacher_label.grid(row=4,column=2,padx=15,pady=0,sticky=W)

        teacher_entry=ttk.Entry(class_Student_frame,textvariable=self.var_teacher,width=18,font=("times new roman",13,"bold"))
        teacher_entry.grid(row=4,column=3,padx=6,pady=0,sticky=W)




        # radio button1
        self.var_radio1=StringVar()
        radiobtn1=ttk.Radiobutton(class_Student_frame,variable=self.var_radio1,text="Take Photo Sample",value="Yes")
        radiobtn1.grid(row=6,column=0)

        # radio button2
        radiobtn2=ttk.Radiobutton(class_Student_frame,variable=self.var_radio1,text="No Photo Sample",value="No")
        radiobtn2.grid(row=6,column=2)

        # buttons frame
        btn_frame=Frame(class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=7,y=180,width=664, height=41)

        # save button
        save_btn=Button(btn_frame,text="Save",command=self.add_data,width=14,height=0,font=("times new roman", 14, "bold"),bg="green")
        save_btn.grid(row=0,column=0,padx=1, pady=0)

        # update button
        update_btn=Button(btn_frame,text="Update",command=self.update_data, width=14,height=0,font=("times new roman", 14, "bold"),bg="lightgreen")
        update_btn.grid(row=0,column=1,padx=1, pady=0)

        # delete button
        delete_btn=Button(btn_frame,text="Delete",command=self.delete_data,width=14,height=0,font=("times new roman", 14, "bold"),bg="red")
        delete_btn.grid(row=0,column=2,padx=1, pady=0)

        # reset button
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=14,height=0,font=("times new roman", 14, "bold"),bg="orange")
        reset_btn.grid(row=0,column=3,padx=1, pady=0)

         # buttons frame
        btn_frame1=Frame(class_Student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame1.place(x=7,y=222,width=664, height=41)

        # take photo button
        take_photo_btn=Button(btn_frame1,command=self.generate_dataset,text="Take photo ",width=29,height=0,font=("times new roman", 14, "bold"),bg="skyblue")
        take_photo_btn.grid(row=0,column=0,padx=1, pady=0)

        # update photo button
        update_photo_btn=Button(btn_frame1,text="Update Photo",width=29,height=0,font=("times new roman", 14, "bold"),bg="lightblue")
        update_photo_btn.grid(row=0,column=1,padx=1, pady=0)

        

       # Right lable frame
        Right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details", font=("times new roman", 14, "bold"))
        Right_frame.place(x=740, y=10, width=724, height=540)

        img_right=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\right pic111.jpg")
        img_right=img_right.resize((694,130),Image.LANCZOS)
        self.photoimg_right=ImageTk.PhotoImage(img_right)

        f_lbl=Label(Right_frame , image=self.photoimg_right)
        f_lbl.place(x=5, y=0, width=708, height=100)

        # ============Search System============
        Search_frame = LabelFrame(Right_frame, bd=2, bg="white", relief=RIDGE, text="Search System", font=("times new roman", 14, "bold"))
        Search_frame.place(x=10, y=102, width=699, height=70)

        search_label=Label(Search_frame,text="Search By:",font=("times new roman", 16, "bold"),bg="Yellow")
        search_label.grid(row=0,column=0,padx=15,pady=1,sticky=W)

        self.var_com_search=StringVar()
        Search_combo=ttk.Combobox(Search_frame,textvariable=self.var_com_search,font=("times new roman", 12, "bold"),width=12,state="read only")
        Search_combo["values"]=("Select","Name","Student_id","Roll", "Mobile")
        Search_combo.current(0)
        Search_combo.grid(row=0,column=1,padx=5,pady=4,sticky=W)

        self.var_search=StringVar()
        search_entry=ttk.Entry(Search_frame,textvariable=self.var_search,width=12,font=("times new roman",13,"bold"))
        search_entry.grid(row=0,column=2,padx=6,pady=0,sticky=W)

        search_photo_btn=Button(Search_frame,command=self.search_data,text="Search",width=12,height=0,font=("times new roman", 14, "bold"),bg="grey")
        search_photo_btn.grid(row=0,column=3,padx=1, pady=0)

        # update photo button
        ShowAll_photo_btn=Button(Search_frame,command=self.fetch_data,text="Show All",width=12,height=0,font=("times new roman", 14, "bold"),bg="cyan")
        ShowAll_photo_btn.grid(row=0,column=4,padx=5, pady=0)

        # ============Table frame=========
        table_frame = Frame(Right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=9, y=180, width=699, height=320)

        # Scroll bar
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,column=("dep","year","course","sem","id","roll","name","div","dob","gender","mobile","email","address","teacher","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("dep",text="Department")
        self.student_table.heading("year",text="Year")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("sem",text="Semester")
        self.student_table.heading("id",text="Student_id")
        self.student_table.heading("roll",text="Roll")
        self.student_table.heading("name",text="Name")
        self.student_table.heading("div",text="Division")
        self.student_table.heading("dob",text="DOB")
        self.student_table.heading("gender",text="Gender")
        self.student_table.heading("mobile",text="Mobile")
        self.student_table.heading("email",text="Email Id")
        self.student_table.heading("address",text="Address")
        self.student_table.heading("teacher",text="Teacher Name")
        self.student_table.heading("photo",text="PhotoSampleStatus")
        self.student_table["show"]="headings"

        self.student_table.column("dep",width=140)
        self.student_table.column("year",width=140)
        self.student_table.column("course",width=140)
        self.student_table.column("sem",width=140)
        self.student_table.column("id",width=140)
        self.student_table.column("roll",width=140)
        self.student_table.column("name",width=140)
        self.student_table.column("div",width=140)
        self.student_table.column("dob",width=140)
        self.student_table.column("gender",width=140)
        self.student_table.column("mobile",width=140)
        self.student_table.column("email",width=140) 
        self.student_table.column("address",width=140)
        self.student_table.column("email",width=140)
        self.student_table.column("teacher",width=140)  
        self.student_table.column("photo",width=140)

        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()

    # ============Function Declaration============
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="" or  self.var_roll.get()=="":

            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(

                                                                                                    self.var_dep.get(),
                                                                                                    self.var_year.get(),
                                                                                                    self.var_course.get(),
                                                                                                    self.var_semester.get(),
                                                                                                    self.var_std_id.get(),
                                                                                                    self.var_roll.get(),
                                                                                                    self.var_std_name.get(),
                                                                                                    self.var_div.get(),
                                                                                                    self.var_dob.get(),
                                                                                                    self.var_gender.get(),
                                                                                                    self.var_mobile.get(),
                                                                                                    self.var_email.get(),
                                                                                                    self.var_address.get(),
                                                                                                    self.var_teacher.get(),
                                                                                                    self.var_radio1.get()

                                                                                             ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student details has been added Successfully",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)
    #         # pass
    #         # messagebox.showinfo("Success","You are Welcome")

    # ===================fetch data========================  
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close() 

           
    #  ================get cursor=============
    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]

        self.var_dep.set(data[0]),
        self.var_year.set(data[1]),
        self.var_course.set(data[2]),
        self.var_semester.set(data[3]),
        self.var_std_id.set(data[4]),
        self.var_roll.set(data[5]),
        self.var_std_name.set(data[6]),
        self.var_div.set(data[7]),
        self.var_dob.set(data[8]),
        self.var_gender.set(data[9]),
        self.var_mobile.set(data[10]),
        self.var_email.set(data[11]),
        self.var_address.set(data[12]),
        self.var_teacher.set(data[13]),
        self.var_radio1.set(data[14])

    # # ==========update function==========
    def update_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root) 
        else:
            try:
                Update=messagebox.askyesno("Update","Do you want to update this student details",parent=self.root) 
                if Update>0:
                    conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
                    my_cursor=conn.cursor()
                    my_cursor.execute("Update student set Dep=%s,Year=%s,Course=%s,Semester=%s,Roll=%s,Name=%s,Division=%s,Dob=%s,Gender=%s,Mobile=%s,Email=%s,Address=%s,Teacher=%s,PhotoSample=%s where Student_id=%s",(
                                                                                                                           
                                                                                                    self.var_dep.get(),
                                                                                                    self.var_year.get(),
                                                                                                    self.var_course.get(),
                                                                                                    self.var_semester.get(),
                                                                                                    self.var_roll.get(), 
                                                                                                    self.var_std_name.get(),
                                                                                                    self.var_div.get(),
                                                                                                    self.var_dob.get(),
                                                                                                    self.var_gender.get(),
                                                                                                    self.var_mobile.get(),
                                                                                                    self.var_email.get(),
                                                                                                    self.var_address.get(),
                                                                                                    self.var_teacher.get(),
                                                                                                    self.var_radio1.get(),
                                                                                                    self.var_std_id.get()   
                                                                                                    ))
                else:
                    if not Update:   
                        return 
                messagebox.showinfo("Success","Student details successfully update complete",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close() 
            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

    # ===================Delete function==============     
    def delete_data(self):
        if self.var_roll.get()=="":
            messagebox.showerror("Error","Student Roll must be required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student Delete Page","Do you want to delete this student",parent=self.root)
                if delete>0:
                    conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
                    my_cursor=conn.cursor()
                    sql="delete from student where Student_id=%s"
                    val=(self.var_std_id.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete","Successfully deleted student details",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root) 

    # ==============Reset=============  
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_year.set("Select Year")
        self.var_course.set("Select Course")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_roll.set("")
        self.var_std_name.set("")
        self.var_div.set("Select Division")
        self.var_dob.set("")
        self.var_gender.set("Select Gender")
        self.var_mobile.set("")
        self.var_email.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("") 

    #==============Serach Data===================
    def search_data(self):
        if self.var_com_search.get()=="" or self.var_search.get()=="":
            messagebox.showerror("Error","Please select option")  
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
                my_cursor=conn.cursor()
                my_cursor.execute("select * from student where " +str(self.var_com_search.get())+" LIKE '%"+str(self.var_search.get())+"%'")
                data=my_cursor.fetchall()
                if len(data)!=0:
                    self.student_table.delete(*self.student_table.get_children())
                    for i in data:
                        self.student_table.insert("",END,values=i)
                    conn.commit()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)             


    #======================Generate data set OR Take photo sample=======================
    def generate_dataset(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root) 
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
                my_cursor=conn.cursor()
                my_cursor.execute("select * from student")
                myresult=my_cursor.fetchall()
                id=0
                for x in myresult:
                    id+=1
                my_cursor.execute("Update student set Dep=%s,Year=%s,Course=%s,Semester=%s,Roll=%s,Name=%s,Division=%s,Dob=%s,Gender=%s,Mobile=%s,Email=%s,Address=%s,Teacher=%s,PhotoSample=%s where Student_id=%s",(    
                                                                                                    self.var_dep.get(),
                                                                                                    self.var_year.get(),
                                                                                                    self.var_course.get(),
                                                                                                    self.var_semester.get(),
                                                                                                    self.var_roll.get(), 
                                                                                                    self.var_std_name.get(),
                                                                                                    self.var_div.get(),
                                                                                                    self.var_dob.get(),
                                                                                                    self.var_gender.get(),
                                                                                                    self.var_mobile.get(),
                                                                                                    self.var_email.get(),
                                                                                                    self.var_address.get(),
                                                                                                    self.var_teacher.get(),
                                                                                                    self.var_radio1.get(),
                                                                                                    self.var_std_id.get()==id+1   
                                                                                                    ))
                conn.commit() 
                self.fetch_data()
                self.reset_data()
                conn.close()  

                # =================Load predefined data on face frontals from opencv===========
                face_classifier = cv2.CascadeClassifier(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\haarcascade_frontalface_default.xml")
                # face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                def face_cropped(img):
                    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces=face_classifier.detectMultiScale(gray,1.3,5)
                    #scaling factor=1.3
                    #Minimum Neighbour=5

                    for(x,y,w,h) in faces:
                        face_cropped=img[y:y+h,x:x+w]
                        return face_cropped
                    
                cap=cv2.VideoCapture(0)
                img_id=0
                while True:
                    ret,my_frame=cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id+=1
                        face=cv2.resize(face_cropped(my_frame),(450,450))
                        face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                        path = r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\data"
                        file_name_path =  os.path.join(path, "user."+str(id)+"."+str(img_id)+".jpg")
                        path = r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\data"
                        # if not os.path.exists(path):
                        #    os.makedirs(path)  
                        # file_name_path="data/user."+str(id)+"."+str(img_id)+".jpg"
                        cv2.imwrite(file_name_path,face)
                        cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                        cv2.imshow("Cropped Face",face)
                    if cv2.waitKey(1)==13 or int(img_id)==100:
                        break

                cap.release()
                cv2.destroyAllWindows()  
                messagebox.showinfo("Result","Generatingt data sets completed!!!")
            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)  





                   
                                                                                                                                                               
               
             
if __name__ == "__main__":
    root=Tk()
    obj=Student (root)
    root.mainloop()