from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import os
import cv2
import numpy as np
from PIL import Image
from app_config import get_path, load_tk_image, should_stop_cv2_window

class Train:

    def __init__(self,root):
        self.root=root
        self.root.geometry("1366x768+0+0")
        self.root.title("Train Pannel")
        self._closing=False
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # This part is image labels setting start 
        # first header image  
        self.photoimg=load_tk_image(os.path.join("Images_GUI", "banner.jpg"), (1366,130))

        # set image as lable
        f_lb1 = Label(self.root,image=self.photoimg)
        f_lb1.place(x=0,y=0,width=1366,height=130)

        # backgorund image 
        self.photobg1=load_tk_image(os.path.join("Images_GUI", "t_bg1.jpg"), (1366,768))

        # set image as lable
        bg_img = Label(self.root,image=self.photobg1)
        bg_img.place(x=0,y=130,width=1366,height=768)


        #title section
        title_lb1 = Label(bg_img,text="Welcome to Training Pannel",font=("verdana",30,"bold"),bg="white",fg="navyblue")
        title_lb1.place(x=0,y=0,width=1366,height=45)

        # Create buttons below the section 
        # ------------------------------------------------------------------------------------------------------------------- 
        # Training button 1
        self.std_img1=load_tk_image(os.path.join("Images_GUI", "t_btn1.png"), (180,180))

        std_b1 = Button(bg_img,command=self.train_classifier,image=self.std_img1,cursor="hand2")
        std_b1.place(x=600,y=170,width=180,height=180)

        std_b1_1 = Button(bg_img,command=self.train_classifier,text="Train Dataset",cursor="hand2",font=("tahoma",15,"bold"),bg="white",fg="navyblue")
        std_b1_1.place(x=600,y=350,width=180,height=45)

    # ==================Create Function of Traing===================
    def train_classifier(self):
        data_dir=get_path("data_img")
        if not os.path.isdir(data_dir):
            messagebox.showerror("Error", f"Dataset directory not found:\n{data_dir}", parent=self.root)
            return

        image_paths=[
            os.path.join(data_dir, file)
            for file in os.listdir(data_dir)
            if os.path.isfile(os.path.join(data_dir, file))
        ]
        if not image_paths:
            messagebox.showerror("Error", "No training images found in data_img!", parent=self.root)
            return
        
        faces=[]
        ids=[]

        cancelled=False
        try:
            for idx, image in enumerate(image_paths):
                if self._closing:
                    cancelled=True
                    break
                parts = os.path.split(image)[1].split('.')
                if len(parts) < 3 or not parts[1].isdigit():
                    continue
                img=Image.open(image).convert('L') # conver in gray scale 
                imageNp = cv2.resize(np.array(img,'uint8'), (200, 200))
                id=int(parts[1])

                faces.append(imageNp)
                ids.append(id)

                if idx % 10 == 0:
                    cv2.imshow("Training",imageNp)
                    if should_stop_cv2_window("Training"):
                        cancelled=True
                        break
            
            if cancelled:
                return
            if not faces:
                messagebox.showerror("Error", "No valid labeled images found in data_img!", parent=self.root)
                return

            ids=np.array(ids)
            
            #=================Train Classifier=============
            clf= cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces,ids)
            clf.write(get_path("clf.xml"))
        finally:
            cv2.destroyAllWindows()

        if not cancelled and not self._closing:
            messagebox.showinfo("Result","Training Dataset Complated!",parent=self.root)

    def on_close(self):
        self._closing=True
        cv2.destroyAllWindows()
        try:
            self.root.destroy()
        except Exception:
            pass




if __name__ == "__main__":
    root=Tk()
    obj=Train(root)
    root.mainloop()