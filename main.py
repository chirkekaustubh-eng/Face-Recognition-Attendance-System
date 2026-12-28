
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import cv2
from train import Train
from PIL import Image, ImageTk
from student import Student
from face_recognition import Face_Recognition
from attendance import Attendance
import os


class Face_Recognition_System:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face_Recognition_System")
        self.root.protocol("WM_DELETE_WINDOW", self.Close)

        # Project image folder
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.image_dir = os.path.join(self.base_dir, "college_images")

        # Image loading function
        def load_image(filename, size):
            image_path = os.path.join(self.image_dir, filename)

            if not os.path.exists(image_path):
                messagebox.showerror(
                    "Image Not Found",
                    f"Cannot find image:\n{image_path}"
                )
                raise FileNotFoundError(image_path)

            img = Image.open(image_path)
            img = img.resize(size, Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(img)

        # Header image
        self.photoimg = load_image(
            "BestFacialRecognition.jpg", (1366, 130)
        )

        f_lb1 = Label(self.root, image=self.photoimg)
        f_lb1.place(x=0, y=0, width=1366, height=130)

        # Background image
        self.photobg1 = load_image(
            "university.jpg", (1366, 768)
        )

        bg_img = Label(self.root, image=self.photobg1)
        bg_img.place(x=0, y=130, width=1366, height=638)

        # Title
        title_lb1 = Label(
            bg_img,
            text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="red"
        )
        title_lb1.place(x=0, y=0, width=1366, height=45)

        # Student button
        self.std_img1 = load_image("student1.jpg", (180, 180))

        std_b1 = Button(
            bg_img,
            command=self.student_pannels,
            image=self.std_img1,
            cursor="hand2"
        )
        std_b1.place(x=250, y=100, width=180, height=180)

        std_b1_1 = Button(
            bg_img,
            command=self.student_pannels,
            text="Student Pannel",
            cursor="hand2",
            font=("tahoma", 15, "bold"),
            bg="white",
            fg="navyblue"
        )
        std_b1_1.place(x=250, y=280, width=180, height=45)

        # Face Detector button
        self.det_img1 = load_image("face_detector1.jpg", (180, 180))

        det_b1 = Button(
            bg_img,
            command=self.face_rec,
            image=self.det_img1,
            cursor="hand2"
        )
        det_b1.place(x=480, y=100, width=180, height=180)

        det_b1_1 = Button(
            bg_img,
            command=self.face_rec,
            text="Face Detector",
            cursor="hand2",
            font=("tahoma", 15, "bold"),
            bg="white",
            fg="navyblue"
        )
        det_b1_1.place(x=480, y=280, width=180, height=45)

        # Attendance button
        self.att_img1 = load_image("attendance_2.jpg", (180, 180))

        att_b1 = Button(
            bg_img,
            command=self.attendance_pannel,
            image=self.att_img1,
            cursor="hand2"
        )
        att_b1.place(x=710, y=100, width=180, height=180)

        att_b1_1 = Button(
            bg_img,
            command=self.attendance_pannel,
            text="Attendance",
            cursor="hand2",
            font=("tahoma", 15, "bold"),
            bg="white",
            fg="navyblue"
        )
        att_b1_1.place(x=710, y=280, width=180, height=45)

        # Train button
        self.tra_img1 = load_image("Train.jpg", (180, 180))

        tra_b1 = Button(
            bg_img,
            command=self.train_pannels,
            image=self.tra_img1,
            cursor="hand2"
        )
        tra_b1.place(x=940, y=100, width=180, height=180)

        tra_b1_1 = Button(
            bg_img,
            command=self.train_pannels,
            text="Data Train",
            cursor="hand2",
            font=("tahoma", 15, "bold"),
            bg="white",
            fg="navyblue"
        )
        tra_b1_1.place(x=940, y=280, width=180, height=45)

        # Exit button
        self.exi_img1 = load_image("exit.jpg", (180, 180))

        exi_b1 = Button(
            bg_img,
            command=self.Close,
            image=self.exi_img1,
            cursor="hand2"
        )
        exi_b1.place(x=940, y=330, width=180, height=180)

        exi_b1_1 = Button(
            bg_img,
            command=self.Close,
            text="Exit",
            cursor="hand2",
            font=("tahoma", 15, "bold"),
            bg="white",
            fg="navyblue"
        )
        exi_b1_1.place(x=940, y=510, width=180, height=45)

    # Open dataset folder
    def open_img(self):
        dataset_path = os.path.join(self.base_dir, "dataset")

        if os.path.exists(dataset_path):
            os.startfile(dataset_path)
        else:
            messagebox.showerror(
                "Error",
                "Dataset folder not found!"
            )

    # Student panel
    def student_pannels(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    # Training panel
    def train_pannels(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    # Face recognition panel
    def face_rec(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    # Attendance panel
    def attendance_pannel(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)

    # Close application
    def Close(self):
        for child in list(self.root.winfo_children()):
            if isinstance(child, Toplevel):
                try:
                    child.destroy()
                except Exception:
                    pass
        try:
            cv2.destroyAllWindows()
        except Exception:
            pass
        try:
            self.root.destroy()
        except Exception:
            pass
        if isinstance(self.root, Tk):
            self.root.quit()


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
