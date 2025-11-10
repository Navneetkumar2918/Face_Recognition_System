from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os

class Developer:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")


        
        tittle_lbl=Label(self.root,text="DEVELOPER",font=("Georgia",35,"bold"),bg="white",fg="blue")
        tittle_lbl.place(x=0,y=3,width=1533,height=45)

        img_top=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Developer inside.jpg")
        img_top=img_top.resize((1535,738),Image.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root , image=self.photoimg_top)
        f_lbl.place(x=0, y=50, width=1535, height=738)

        #============Manin frane===========
        main_frame=Frame(f_lbl,bd=2)
        main_frame.place(x=0,y=0,width=1535,height=218)

        #==============Developer info==================
        dev_label=Label(main_frame,text="Hello! This is Navneet kumar",font=("Cambria", 32, "bold"), fg="purple")
        dev_label.place(relx=0.5, y=2, anchor="n") 

        dev_label=Label(main_frame,text="I am a Full Stack Developer",font=("Cambria", 32, "bold"), fg="purple")
        dev_label.place(relx=0.5, y=52, anchor="n") 

        dev_label=Label(main_frame,text="Education: B.Tech (CSE) National Institute of Technology, Silchar, Assam",font=("Cambria", 30, "bold"), fg="purple")
        dev_label.place(relx=0.5, y=102, anchor="n") 

        dev_label=Label(main_frame,text="Email id: navneetkumar18112002@gmail.com",font=("Cambria", 30, "bold"), fg="purple")
        dev_label.place(relx=0.5, y=152, anchor="n") 
    

if __name__ == "__main__":
    root=Tk()
    obj=Developer (root)
    root.mainloop()