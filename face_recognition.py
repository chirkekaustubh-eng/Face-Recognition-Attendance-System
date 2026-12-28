from tkinter import *
from tkinter import ttk
import os
import cv2
import numpy as np
from tkinter import messagebox
from datetime import datetime
from app_config import get_db_connection, get_path, load_tk_image, should_stop_cv2_window

class Face_Recognition:

    def __init__(self,root):
        self.root=root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face Recognition Pannel")
        self._closing=False
        self._in_camera_loop=False
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # This part is image labels setting start 
        # first header image  
        self.photoimg=load_tk_image(os.path.join("college_images", "st.jpg"), (1366,130))

        # set image as lable
        f_lb1 = Label(self.root,image=self.photoimg)
        f_lb1.place(x=0,y=0,width=1366,height=130)

        # backgorund image 
        self.photobg1=load_tk_image(os.path.join("Images_GUI", "bg2.jpg"), (1366,768))

        # set image as lable
        bg_img = Label(self.root,image=self.photobg1)
        bg_img.place(x=0,y=130,width=1366,height=768)


        #title section
        title_lb1 = Label(bg_img,text="Welcome to Face Recognition Pannel",font=("verdana",30,"bold"),bg="white",fg="navyblue")
        title_lb1.place(x=0,y=0,width=1366,height=45)

        # Create buttons below the section 
        # ------------------------------------------------------------------------------------------------------------------- 
        # Training button 1
        self.std_img1=load_tk_image(os.path.join("Images_GUI", "f_det.jpg"), (180,180))

        std_b1 = Button(bg_img,command=self.face_recog,image=self.std_img1,cursor="hand2")
        std_b1.place(x=600,y=170,width=180,height=180)

        std_b1_1 = Button(bg_img,command=self.face_recog,text="Face Detector",cursor="hand2",font=("tahoma",15,"bold"),bg="white",fg="navyblue")
        std_b1_1.place(x=600,y=350,width=180,height=45)
    #=====================Attendance===================

    def mark_attendance(self,i,r,n):
        csv_path = get_path("attendance.csv")
        if not os.path.exists(csv_path):
            with open(csv_path, "w", newline="\n") as f:
                pass
        with open(csv_path,"r+",newline="\n") as f:
            myDatalist=f.readlines()
            name_list=[]
            for line in myDatalist:
                entry=line.split(",")
                if entry[0].strip():
                    name_list.append(entry[0].strip())

            if str(i).strip() not in name_list:
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.writelines(f"\n{i}, {r}, {n}, {dtString}, {d1}, Present")


    #================face recognition==================
    def face_recog(self):
        cascade_path = get_path("haarcascade_frontalface_default.xml")
        clf_path = get_path("clf.xml")
        if not os.path.exists(clf_path):
            messagebox.showerror("Error", "Trained model clf.xml not found! Please run Data Train first.", parent=self.root)
            return

        conn = None
        cursor = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
        except Exception as es:
            messagebox.showerror("Database Error", f"Cannot connect to database:\n{str(es)}", parent=self.root)
            return

        def draw_boundray(img,classifier,scaleFactor,minNeighbors,color,text,clf):
            gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            featuers=classifier.detectMultiScale(gray_image,scaleFactor,minNeighbors)

            coord=[]
            
            for (x,y,w,h) in featuers:
                roi = gray_image[y:y+h,x:x+w]
                if roi.size == 0:
                    continue
                face_roi = cv2.resize(roi, (200, 200))
                id,predict=clf.predict(face_roi)

                confidence=int((100*(1-predict/300)))

                cursor.execute("SELECT Name, Roll_No, Student_ID FROM student WHERE Student_ID=%s", (str(id),))
                row = cursor.fetchone()

                if confidence >= 70 and row is not None:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                    n, r, i = str(row[0]), str(row[1]), str(row[2])
                    cv2.putText(img,f"Student_ID:{i}",(x,y-80),cv2.FONT_HERSHEY_COMPLEX,0.8,(64,15,223),2)
                    cv2.putText(img,f"Name:{n}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(64,15,223),2)
                    cv2.putText(img,f"Roll-No:{r}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(64,15,223),2)
                    self.mark_attendance(i,r,n)
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,f"Unknown Face ({confidence}%)",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,0),3)    

                coord=[x,y,w,h]
            
            return coord    


        #==========
        def recognize(img,clf,faceCascade):
            coord=draw_boundray(img,faceCascade,1.2,5,(255,25,255),"Face",clf)
            return img
        
        faceCascade=cv2.CascadeClassifier(cascade_path)
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read(clf_path)

        videoCap=cv2.VideoCapture(0)
        if not videoCap.isOpened():
            conn.close()
            messagebox.showerror("Camera Error", "Could not open webcam (VideoCapture 0).", parent=self.root)
            return

        self._in_camera_loop = True
        try:
            while not self._closing:
                try:
                    if not self.root.winfo_exists():
                        self._closing = True
                        break
                    self.root.update()
                except Exception:
                    self._closing = True
                    break

                ret,img=videoCap.read()
                if not ret or img is None:
                    break
                img=recognize(img,clf,faceCascade)
                cv2.imshow("Face Detector",img)

                if should_stop_cv2_window("Face Detector"):
                    break
        finally:
            self._in_camera_loop = False
            videoCap.release()
            cv2.destroyAllWindows()
            if cursor is not None:
                cursor.close()
            if conn is not None:
                conn.close()
            if self._closing:
                try:
                    self.root.destroy()
                except Exception:
                    pass

    def on_close(self):
        self._closing = True
        if not self._in_camera_loop:
            cv2.destroyAllWindows()
            try:
                self.root.destroy()
            except Exception:
                pass




if __name__ == "__main__":
    root=Tk()
    obj=Face_Recognition(root)
    root.mainloop()