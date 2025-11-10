from tkinter import* 
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
from register import Register
import mysql.connector
from main import Face_Recognition_System


def main():
    win=Tk()
    app=Login_Window(win)
    win.mainloop()


class Login_Window:
    def __init__(self,root):
        self.root=root
        self.root.title("Login")
        self.root.geometry("1530x790+0+0")

        # variables 
        self.var_email=StringVar()
        self.var_pass=StringVar()
#         self.var_pwd=StringVar()

        img_top=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Login Bg img.jpg")
        img_top=img_top.resize((1535,793),Image.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root , image=self.photoimg_top)
        f_lbl.place(x=0, y=0, width=1535, height=793)

        frame= Frame(self.root,bg="white")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=340, height=450)
        # frame.place(x=560,y=170,width=340,height=450)

        img1=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\login icon.jpg")
        img1=img1.resize((140,140),Image.LANCZOS)
        self.photoimage1=ImageTk.PhotoImage(img1)
        lb1img1 = Label(image=self.photoimage1,bg="white")
        lb1img1.place(x=717,y=175, width=100,height=100)

        get_str = Label(frame,text="Login",font=("times new roman",22,"bold"),fg="Black",bg="White")
        get_str.place(x=132,y=100)

        #==============label1============== 
        username =lb1= Label(frame,text="Username:",font=("times new roman",15,"bold"),fg="black",bg="white")
        username.place(x=30,y=160)

        #==============entry1================ 
        self.txtuser=ttk.Entry(frame,textvariable=self.var_email,font=("times new roman",15,"bold"))
        self.txtuser.place(x=33,y=190,width=270)


        #===============label2===============
        pwd =lb1= Label(frame,text="Password:",font=("times new roman",15,"bold"),fg="black",bg="white")
        pwd.place(x=30,y=230)

        #================entry2================ 
        self.txtpwd=ttk.Entry(frame,textvariable=self.var_pass,font=("times new roman",15,"bold"))
        self.txtpwd.place(x=33,y=260,width=270)


        # Creating Button Login
        loginbtn=Button(frame,command=self.login,text="Login",font=("times new roman",15,"bold"),bd=0,relief=RIDGE,fg="#002B53",bg="sky blue",activeforeground="white",activebackground="#007ACC")
        loginbtn.place(x=33,y=320,width=270,height=35)


        # Creating Button Registration
        loginbtn=Button(frame,text="New User Register",command=self.register_window,font=("times new roman",10,"bold"),bd=0,relief=RIDGE,fg="white",bg="#00534D",activeforeground="Dark blue",activebackground="#00B475")
        loginbtn.place(x=33,y=380,width=130,height=35)


        # Creating Button Forget
        loginbtn=Button(frame,text="Forget Password",command=self.forget_password_window,font=("times new roman",10,"bold"),bd=0,relief=RIDGE,fg="white",bg="#00534D",activeforeground="Dark blue",activebackground="#00B475")
        loginbtn.place(x=180,y=380,width=123,height=35)


    #  THis function is for open register window
    def register_window(self):
        self.new_window=Toplevel(self.root)
        self.app=Register(self.new_window)


    def login(self):
        if (self.txtuser.get()=="" or self.txtpwd.get()==""):
            messagebox.showerror("Error","All Field Required!")
        elif(self.txtuser.get()=="admin" and self.txtpwd.get()=="admin"):
            messagebox.showinfo("Sussessfully","Welcome to Attendance Managment System Using Facial Recognition")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
            my_cursor=conn.cursor()
            
            my_cursor.execute("select * from register where email=%s and password=%s",(
                                                                                   self.var_email.get(),
                                                                                   self.var_pass.get()
                                                                               ))
            row=my_cursor.fetchone()
            if row==None:
                messagebox.showerror("Error","Invalid Username and Password!")
            else:
                open_min=messagebox.askyesno("YesNo","Access only Admin")
                if open_min>0:
                    self.new_window=Toplevel(self.root)
                    self.app=Face_Recognition_System(self.new_window)
                else:
                    if not open_min:
                        return
            conn.commit()
            conn.close()


#=======================Reset Passowrd Function=============================
    def reset_pass(self):
        if self.combo_security_Q.get()=="Select":
            messagebox.showerror("Error","Select the Security Question!",parent=self.root2)
        elif self.txt_security.get()=="":
            messagebox.showerror("Error","Please Enter the Answer!",parent=self.root2)
        elif self.new_password.get()=="":
            messagebox.showerror("Error","Please Enter the New Password!",parent=self.root2)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
            my_cursor=conn.cursor()
            query=("select * from register where email=%s and securityQ=%s and securityA=%s")
            value=(self.txtuser.get(),self.combo_security_Q.get(),self.txt_security.get())
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()
            if row==None:
                messagebox.showerror("Error","Please Enter the Correct Answer!",parent=self.root2)
            else:
                query=("Update register set password=%s where email=%s")
                value=(self.new_password.get(),self.txtuser.get())
                my_cursor.execute(query,value)

                conn.commit()
                conn.close()
                messagebox.showinfo("Info","Successfully Your password has been rest, Please login with new Password!",parent=self.root2)
                self.root2.destroy()
#=======================Reset Passowrd Function=============================  
              


# =====================Forget  Paasword window=========================================
    def forget_password_window(self):
        if self.txtuser.get()=="":
            messagebox.showerror("Error","Please Enter the Email ID to Reset Password!")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
            my_cursor=conn.cursor()
            query=("select * from register where email=%s")
            value=(self.txtuser.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()
            # print(row)

            if row==None:
                messagebox.showerror("Error","Please Enter the Valid Email ID!")
            else:
                conn.close()
                self.root2=Toplevel()
                self.root2.title("Forget Password")
                self.root2.geometry("400x400+610+170")


                l=Label(self.root2,text="Forget Password",font=("times new roman",30,"bold"),fg="#002B53",bg="white")
                l.place(x=0,y=10,relwidth=1)
                # -------------------fields-------------------
                #label1 
            
                security_Q=Label(self.root2,text="Select Security Question",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
                security_Q.place(x=70,y=80)

                #Combo Box1
                self.combo_security_Q= ttk.Combobox(self.root2,font=("times new roman",15,"bold"),state="readonly")
                self.combo_security_Q["values"]=("Select","Your Date of Birth","Your Nick Name","Your Favorite Book")
                self.combo_security_Q.current(0)
                self.combo_security_Q.place(x=70,y=110,width=200)


                #label2 Security Answer
                security_A=Label(self.root2,text="Security Answer",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
                security_A.place(x=70,y=150)

                #entry2 
                self.txt_security=ttk.Entry(self.root2,font=("times new roman",15,"bold"))
                self.txt_security.place(x=70,y=180,width=200)

                #label2 
                new_password =lb1= Label(self.root2,text="New Password:",font=("times new roman",15,"bold"),fg="#002B53",bg="#F2F2F2")
                new_password.place(x=70,y=220)

                #entry2 
                self.new_password=ttk.Entry(self.root2,textvariable=self.var_pass,font=("times new roman",15,"bold"))
                self.new_password.place(x=70,y=250,width=270)

                # Creating Button New Password
                btn=Button(self.root2,command=self.reset_pass,text="Reset Password",font=("times new roman",15,"bold"),bd=0,relief=RIDGE,fg="#fff",bg="#002B53",activeforeground="white",activebackground="#007ACC")
                btn.place(x=70,y=300,width=270,height=35)
# =====================Forget  Paasword window=========================================                


#======================ye register wala code h jo login me paste karna h =========================
class Register:
    def __init__(self,root):
        self.root=root
        self.root.title("Register")
        self.root.geometry("1530x790+0+0")

        # ============ Variables =================
        self.var_fname=StringVar()
        self.var_lname=StringVar()
        self.var_contact=StringVar()
        self.var_email=StringVar()
        self.var_securityQ=StringVar()
        self.var_securityA=StringVar()
        self.var_pass=StringVar()
        self.var_confpass=StringVar()
        self.var_check=IntVar()

        #=============Background image=============
        self.bg=ImageTk.PhotoImage(file=r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Regi bg image.jpg")
        
        bg_lbl=Label(self.root,image=self.bg)
        bg_lbl.place(x=0,y=0, relwidth=1,relheight=1)

        #=============Left image=================
        self.bg1=ImageTk.PhotoImage(file=r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Register left image.jpg")
        left_lbl=Label(self.root , image=self.bg1)
        left_lbl.place(x=60, y=100, width=620, height=550)

        #===========Right lable frame  ================
        frame= Frame(self.root,bg="#F2F2F2")
        frame.place(x=680,y=100,width=800,height=550)

        register_lbl = Label(frame,text="Register Here",font=("Cambria",30,"bold"),fg="#002B53",bg="#F2F2F2")
        register_lbl.place(x=320,y=5)

        #=====================Lable and Entry================
            #label1  First Name
        fname=Label(frame,text="First Name",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
        fname.place(x=140,y=80)

        #entry1 
        self.fname_entry=ttk.Entry(frame,textvariable=self.var_fname,font=("times new roman",15,"bold"))
        self.fname_entry.place(x=140,y=109,width=200)

        #label2  Last Name
        l_name=Label(frame,text="Last Name",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
        l_name.place(x=470,y=80)

        #entry2 
        self.txt_lname=ttk.Entry(frame,textvariable=self.var_lname,font=("times new roman",15,"bold"))
        self.txt_lname.place(x=470,y=109,width=200)
        

        #label1 Contact No.
        contact= Label(frame,text="Contact No.:",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
        contact.place(x=140,y=155)

        #entry1 
        self.txt_contact=ttk.Entry(frame,textvariable=self.var_contact,font=("times new roman",15,"bold"))
        self.txt_contact.place(x=140,y=184,width=200)


        #label2 Email id
        email=Label(frame,text="Email id:",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
        email.place(x=470,y=155)

        #entry2 
        self.txt_email=ttk.Entry(frame,textvariable=self.var_email,font=("times new roman",15,"bold"))
        self.txt_email.place(x=470,y=184,width=200)

    #     # ========================= Section 3 --- 1 Columan=================

        #label1 Select Security Question
        security_Q=Label(frame,text="Select Security Question",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
        security_Q.place(x=140,y=230)

        #Combo Box1
        self.combo_security_Q= ttk.Combobox(frame,textvariable=self.var_securityQ,font=("times new roman",15,"bold"),state="readonly")
        self.combo_security_Q["values"]=("Select","Your Date of Birth","Your Nick Name","Your Favorite Book")
        self.combo_security_Q.current(0)
        self.combo_security_Q.place(x=140,y=259,width=200)


        #label2 Security Answer
        security_A=Label(frame,text="Security Answer",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
        security_A.place(x=470,y=230)

        #entry2 
        self.txt_security=ttk.Entry(frame,textvariable=self.var_securityA,font=("times new roman",15,"bold"))
        self.txt_security.place(x=470,y=259,width=200)

        #label1 Password
        pswd=Label(frame,text="Password",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
        pswd.place(x=140,y=305)

        #entry1 
        self.txt_pswd=ttk.Entry(frame,textvariable=self.var_pass,font=("times new roman",15,"bold"))
        self.txt_pswd.place(x=140,y=334,width=200)


        #label2 Confirm Password
        confirm_pswd=Label(frame,text="Confirm Password",font=("times new roman",18,"bold"),fg="#002B53",bg="#F2F2F2")
        confirm_pswd.place(x=470,y=305)

        #entry2 
        self.txt_confirm_pswd=ttk.Entry(frame,textvariable=self.var_confpass,font=("times new roman",15,"bold"))
        self.txt_confirm_pswd.place(x=470,y=334,width=200)

        # Checkbutton
        self.checkbtn=Checkbutton(frame,variable=self.var_check,text="I Agree the Terms & Conditions",font=("times new roman",13,"bold"),fg="#002B53",bg="#F2F2F2",onvalue=1,offvalue=0)
        self.checkbtn.place(x=140,y=384,width=270)


        # Creating Button Register
        b1=Button(frame,text="Register Now",command=self.register_data,font=("times new roman",15,"bold"),bd=0,relief=RIDGE,fg="#fff",bg="#002B53",activeforeground="white",activebackground="#007ACC")
        b1.place(x=140,y=440,width=250,height=35)

    
        # Creating Button Login
        b1=Button(frame,text="Login Now",command=self.return_login,font=("times new roman",15,"bold"),bd=0,relief=RIDGE,fg="#fff",bg="#002B53",activeforeground="white",activebackground="#007ACC")
        b1.place(x=470,y=440,width=250,height=35)


    #=============Function Declaration=================


    def register_data(self):
        if self.var_fname.get()=="" or self.var_email.get()=="" or self.var_securityQ.get()=="Select":
            messagebox.showerror("Error","All Fields are Required!")
        elif self.var_pass.get() != self.var_confpass.get():
            messagebox.showerror("Error"," Password & Confirm Password must be same!")
        elif self.var_check.get()==0:
            messagebox.showerror("Error","Please Check the Agree Terms and Conditons!")
        else:
        #     messagebox.showinfo("Successfully","Successfully Register!")
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
                my_cursor=conn.cursor()
                query=("select * from register where email=%s")
                value=(self.var_email.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row!=None:
                    messagebox.showerror("Error","User already exist,please try another email")
                else:
                    my_cursor.execute("insert into register values(%s,%s,%s,%s,%s,%s,%s)",(
                                                                                            self.var_fname.get(),
                                                                                            self.var_lname.get(),
                                                                                            self.var_contact.get(),
                                                                                            self.var_email.get(),
                                                                                            self.var_securityQ.get(),
                                                                                            self.var_securityA.get(),
                                                                                            self.var_pass.get()
                    
                                                                                         ))

                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success","Successfully Registerd!",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due to: {str(es)}",parent=self.root)

    def return_login(self):    
        self.root.destroy()      
#=================yaha tak code hai register ka====================                        
    
  
if __name__ == "__main__":
    main()
    