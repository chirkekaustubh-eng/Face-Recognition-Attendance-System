import os
import cv2
import mysql.connector
from PIL import Image, ImageTk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESAMPLE_LANCZOS = getattr(getattr(Image, "Resampling", Image), "LANCZOS", Image.BICUBIC)


def get_path(*parts):
    """Return an absolute path rooted at the project directory."""
    return os.path.join(BASE_DIR, *parts)


def load_tk_image(rel_path, size=None):
    """Load an image relative to the project directory as a Tkinter PhotoImage."""
    image_path = rel_path if os.path.isabs(rel_path) else get_path(rel_path)
    img = Image.open(image_path)
    if size is not None:
        img = img.resize(size, RESAMPLE_LANCZOS)
    return ImageTk.PhotoImage(img)


def should_stop_cv2_window(window_name):
    """Return True if the user pressed Esc/Enter/Q or closed the OpenCV window."""
    key = cv2.waitKey(1) & 0xFF
    if key in (13, 27, ord("q"), ord("Q")):
        return True
    try:
        if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
            return True
    except cv2.error:
        return True
    return False


def get_db_connection(database=True):
    """Create and return a MySQL connection for the application."""
    kwargs = {
        "username": os.environ.get("DB_USER", "root"),
        "password": os.environ.get("DB_PASSWORD", "root"),
        "host": os.environ.get("DB_HOST", "localhost"),
        "port": int(os.environ.get("DB_PORT", "3306")),
    }
    if database:
        kwargs["database"] = os.environ.get("DB_NAME", "face_recognition")
    return mysql.connector.connect(**kwargs)
