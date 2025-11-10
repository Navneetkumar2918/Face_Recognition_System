from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
from time import strftime
from datetime import datetime
import mysql.connector
import cv2
import os
import numpy as np

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Title Label
        tittle_lbl = Label(self.root, text="FACE RECOGNITION SYSTEM", font=("Georgia", 35, "bold"), bg="white", fg="blue")
        tittle_lbl.place(x=0, y=3, width=1533, height=45)

        # Left Image
        img_left = Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\face_reco_left_img.jpeg")
        img_left = img_left.resize((765, 730), Image.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)
        f_lbl_left = Label(self.root, image=self.photoimg_left)
        f_lbl_left.place(x=0, y=60, width=771, height=730)

        # Right Image
        img_right = Image.open(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\face_reco_image\face reco right img.jpg")
        img_right = img_right.resize((765, 730), Image.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)
        f_lbl_right = Label(self.root, image=self.photoimg_right)
        f_lbl_right.place(x=765, y=60, width=775, height=730)

        # Face Recognition Button
        btn1_text = Button(f_lbl_right, text="FACE RECOGNITION", command=self.face_recog,
                           cursor="hand2", font=("Mono Space", 25, "bold"),
                           bg="light sky blue", fg="Yellow")
        btn1_text.place(x=180, y=650, width=400, height=50)


    # ================= Attendance ==================
    def mark_attendance(self, i, r, n, d):
     attendance_path = r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\Attendance.csv"

    # Agar file exist nahi karti, to create karo aur header daal do
     if not os.path.exists(attendance_path):
        with open(attendance_path, "w", newline="\n") as f:
            f.writelines("Id,Roll,Name,Department,Time,Date,Status\n")

    # Attendance mark karna
     with open(attendance_path, "r+", newline="\n") as f:
        myDataList = f.readlines()
        name_list = []
        for line in myDataList:
            entry = line.split(",")
            name_list.append(entry[0])
        if (i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list):
            now = datetime.now()
            dtString = now.strftime("%H:%M:%S")
            d1 = now.strftime("%d/%m/%Y")
            f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")


    # ================= Face Recognition ==================
    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)


            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x,y), (x+w,y+h), color, 3)
                id, predict = clf.predict(gray_image[y:y+h,x:x+w])
                confidence = int((100*(1-predict/300)))

                conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
                my_cursor=conn.cursor()

                my_cursor.execute("select Name from student where Student_id="+str(id))
                n=my_cursor.fetchone()
                n="+".join(n)

                my_cursor.execute("select Roll from student where Student_id="+str(id))
                r=my_cursor.fetchone()
                r="+".join(r)

                my_cursor.execute("select Dep from student where Student_id="+str(id))
                d=my_cursor.fetchone()
                d="+".join(d)

                my_cursor.execute("select Student_id from student where Student_id="+str(id))
                i=my_cursor.fetchone()
                i="+".join(i)



                if confidence > 77:
                    cv2.putText(img,f"Id:{i}",(x,y-90),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Roll:{r}",(x,y-60),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Name:{n}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Department:{d}",(x,y),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    self.mark_attendance(i,r,n,d)
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"Unknown Face",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)   

                coord=[x,y,w,h]    
            return coord
          
        def recognize(img,clf,faceCascade):
            coord=draw_boundary(img,faceCascade,1.1,10,(255,25,255),"face",clf)
            return img
        
        faceCascade = cv2.CascadeClassifier(r"C:\Users\Navneet Kumar\Desktop\My projects\Face_Recognition_System\haarcascade_frontalface_default.xml")

        # faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

        #======================
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap=cv2.VideoCapture(0)

        while True:
            ret,img=video_cap.read()
            img=recognize(img,clf,faceCascade)
            cv2.imshow("Welcome to Face Recognition",img)

            if cv2.waitKey(1)==13:
                break
        video_cap.release()
        cv2.destroyAllWindows()  


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
    












