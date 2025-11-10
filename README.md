# 🎓 Face Recognition Attendance System using Python & OpenCV

This project is an AI-based attendance system that uses **face recognition** to mark student attendance automatically.  
It eliminates the need for manual attendance and ensures accurate, real-time monitoring of student presence.  
Built with **Python, Tkinter, OpenCV, and MySQL**, this system offers an easy-to-use interface for both students and administrators.

---

## 🚀 Features

- 🧍‍♂️ **Face Detection & Recognition** — Automatically detects and recognizes faces in real-time using OpenCV.  
- 📋 **Attendance Marking** — Marks attendance automatically in both **MySQL database** and **CSV file**.  
- 🧾 **Student Management System** — Add, update, delete, and search student information.  
- 🖼️ **Dataset Creation** — Capture and store student face samples to build your dataset.  
- 💾 **Data Storage** — Stores attendance and student details in a secure MySQL database.  
- 🪟 **Graphical User Interface (GUI)** — Built with Tkinter for easy and interactive operation.  

---

## 🛠️ Tech Stack

- **Programming Language:** Python  
- **Libraries:** OpenCV, Tkinter, NumPy, Pandas, Pillow, MySQL Connector  
- **Database:** MySQL  
- **IDE Used:** VS Code / PyCharm  

---


## 📁 Project Structure

Face_Recognition_System/
│
├── __pycache__/                        # Python cache files (automatically generated)
│
├── data/                               # Folder containing trained model data and encodings
│
├── face_reco_image/                    # All background images, icons, and GUI-related graphics
│
├── Attendance.csv                      # Stores attendance data in CSV format
│
├── classifier.xml                      # Trained face recognition model (LBPH classifier)
│
├── databaseTest.py                     # For testing database connectivity (MySQL check)
│
├── developer.py                        # Developer info window or section in GUI
│
├── face_recognition.py                 # Core face recognition and attendance marking logic
│
├── haarcascade_frontalface_default.xml # Haar Cascade file for face detection (OpenCV)
│
├── help.py                             # Help/Info window with project details and guide
│
├── login.py                            # Login system for admin/user authentication
│
├── main.py                             # Main GUI dashboard linking all modules together
│
├── register.py                         # Handles new user or admin registration
│
├── student.py                          # Student management system (add, update, delete, search)
│
├── attendance.py                       # Attendance management system (view, update, export)
│
├── train.py                            # Trains the model using collected face images
│
├── README.md                           # Project documentation (this file)
│
└── tempCodeRunnerFile.py               # Temporary file created by VS Code while running code


---

⚙️ Installation & Setup

Follow these simple steps to set up the project on your system 👇

1️⃣ Clone the Repository
```bash
git clone https://github.com/<Navneetkumar2918>/Face_Recognition_System.git
cd Face_Recognition_System

2️⃣ Install Required Libraries
pip install -r requirements.txt

3️⃣ Setup MySQL Database

Open MySQL and create a database, e.g. face_recognition.

Update your MySQL username and password in the .py files where connection is used:
conn = mysql.connector.connect(host="localhost", username="root", password="Navneet1234@@", database="face_recognition")

4️⃣ Run the Application
python attendance.py

💡 Future Enhancements

 🌐 Cloud database integration for remote access

 📱 Mobile app version using Flutter or React Native

 🔊 Voice-based user interface for accessibility

 📈 Analytics dashboard for attendance insights



👨‍💻 Developed By

Navneet Kumar
🎓 B.Tech | Computer Science and Engineering
🏫 National Institute of Technology, Silchar
📍 India


🧾 License

This project is open-source and available under the MIT License.

