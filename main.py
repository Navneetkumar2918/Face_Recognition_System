from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
import tkinter
from student import Student
import os
from time import strftime
from datetime import datetime
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help



class Face_Recognition_System:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        
        # FIRST IMAGE
        img1=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\final face reco.jpg")
        img1=img1.resize((1539,250),Image.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root, image=self.photoimg1)
        f_lbl.place(x=0, y=0, width=1539, height=250)

        #=============Time lable========
        def time():
            string=strftime('%H:%M:%S %p')
            lbl.config(text=string)
            lbl.after(1000,time)

        lbl=Label(f_lbl,font=("Cambria", 19, "bold"), fg="yellow",bg="blue")
        lbl.place(x=0,y=0, width=150,height=50)
        time()    

        # Bg image
        img2=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Background.jpg")
        img2=img2.resize((1539,550),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        bg_img=Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=250, width=1539, height=550)


        # Student first button (Students Details)
        img3 = Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Student_details.jpg")
        img3 = img3.resize((200, 200), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        btn1 = Button(bg_img, image=self.photoimg3,command=self.student_details ,cursor="hand2")
        btn1.place(x=200, y=40, width=200, height=150)

        btn1_text = Button(bg_img, text="Students Details",command=self.student_details,cursor="hand2", font=("Mono Space", 14, "bold"), bg="light sky blue", fg="Yellow")
        btn1_text.place(x=200, y=190, width=200, height=40)

        # Student second button (Face Recognition)
        img4 = Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\face_reco_final_img.jpg")
        img4 = img4.resize((200, 200), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        btn2 = Button(bg_img, image=self.photoimg4, cursor="hand2",command=self.face_data)
        btn2.place(x=510, y=40, width=200, height=150)

        btn2_text = Button(bg_img, text="Face Recognition", cursor="hand2",command=self.face_data, font=("Mono Space", 14, "bold"), bg="light sky blue", fg="Yellow")
        btn2_text.place(x=510, y=190, width=200, height=40)

        # Student third button (Attendance)
        img5 = Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Attendence image.jpg")
        img5 = img5.resize((200, 200), Image.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        btn3 = Button(bg_img, image=self.photoimg5, cursor="hand2",command=self.attendance_data)
        btn3.place(x=820, y=40, width=200, height=150)

        btn3_text = Button(bg_img, text="Attendance", cursor="hand2",command=self.attendance_data, font=("Mono Space", 14, "bold"), bg="light sky blue", fg="Yellow")
        btn3_text.place(x=820, y=190, width=200, height=40)

        # Student fourth button (Train data)
        img6 = Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\train data.jpg")
        img6 = img6.resize((200, 200), Image.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        btn4 = Button(bg_img, image=self.photoimg6, cursor="hand2",command=self.train_data)
        btn4.place(x=1130, y=40, width=200, height=150)

        btn4_text = Button(bg_img, text="Train data", cursor="hand2",command=self.train_data, font=("Mono Space", 14, "bold"), bg="light sky blue", fg="Yellow")
        btn4_text.place(x=1130, y=190, width=200, height=40)

        # Student fifth button(Photos)
        img7=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Photos.jpg")
        img7=img7.resize((200,200),Image.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)

        btn5=Button(bg_img,image=self.photoimg7,cursor="hand2",command=self.open_img)
        btn5.place(x=200,y=270, width=200,height=150)

        btn5_text = Button(bg_img,text="Photos", cursor="hand2",command=self.open_img,font=("Mono Space",14,"bold"),bg="light sky blue",fg="Yellow")
        btn5_text.place(x=200,y=420, width=200,height=40)

         # Student sixth button(Developer)
        img8=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Developer.jpg")
        img8=img8.resize((200,200),Image.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)

        b1=Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.developer_data)
        b1.place(x=510,y=270, width=200,height=190)

        b1_1=Button(bg_img,text="Developer", cursor="hand2",command=self.developer_data,font=("Mono Space",14,"bold"),bg="light sky blue",fg="Yellow")
        b1_1.place(x=510,y=420, width=200,height=40)
    
         # Student seventh button(Help Desk)
        img9=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Help desk final.jpg")
        img9=img9.resize((200,200),Image.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)

        b1=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.Help_data)
        b1.place(x=820,y=270, width=200,height=165)

        b1_1=Button(bg_img,text="Help Desk", cursor="hand2",command=self.Help_data,font=("Mono Space",14,"bold"),bg="light sky blue",fg="Yellow")
        b1_1.place(x=820,y=420, width=200,height=40)

         # Student eighth button(Exit)
        img10=Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\Exit button.jpg")
        img10=img10.resize((200,200),Image.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)

        b1=Button(bg_img,image=self.photoimg10,cursor="hand2",command=self.iExit)
        b1.place(x=1130,y=270, width=200,height=165)

        b1_1=Button(bg_img,text="Exit", cursor="hand2",command=self.iExit,font=("Mono Space",12,"bold"),bg="light sky blue",fg="Yellow")
        b1_1.place(x=1130,y=420, width=200,height=40)

    def open_img(self):
        folder_path = os.path.join(os.path.dirname(__file__), "data")
        os.startfile(folder_path)    

    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are you sure you want to exit?",parent=self.root)  
        if self.iExit>0:
            self.root.destroy()
        else:
            return    


    # ==========Function button=========
    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)

    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)

    def face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window=Toplevel(self.root)
        self.app= Attendance(self.new_window)    

    def developer_data(self):
        self.new_window=Toplevel(self.root)
        self.app= Developer(self.new_window)    

        
    def Help_data(self):
        self.new_window=Toplevel(self.root)
        self.app= help(self.new_window)   
    



     
if __name__ == "__main__":
    root=Tk()
    obj=Face_Recognition_System(root)
    root.mainloop()
