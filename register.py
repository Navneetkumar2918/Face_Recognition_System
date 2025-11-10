from tkinter import* 
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector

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
        b1=Button(frame,text="Login Now",command=self,font=("times new roman",15,"bold"),bd=0,relief=RIDGE,fg="#fff",bg="#002B53",activeforeground="white",activebackground="#007ACC")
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
            # messagebox.showinfo("Successfully","Successfully Register!")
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




if __name__ == "__main__":
    root=Tk()
    app=Register(root)
    root.mainloop()