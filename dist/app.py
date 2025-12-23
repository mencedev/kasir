#initial commit - kasir app
import eel
import os
import sys

# 1. FUNGSI PERBAIKAN PATH (Penting agar EXE bisa menemukan gambar & HTML)
def resource_path(relative_path):
    """ Dapatkan path absolut ke sumber daya, berfungsi untuk dev dan untuk PyInstaller """
    try:
        # PyInstaller membuat folder sementara dan menyimpan path di _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# 2. INISIALISASI EEL
# Karena folder 'static' ada di dalam 'templates', kita cukup init folder templates
eel.init(resource_path('templates'))

USERS = {
    "Orin": {
        "nama": "Qorin Dienastya",
        "password": "123",
        # Path foto disesuaikan dengan struktur folder templates/static/foto/
        "foto": "foto/orin.jpeg" 
    },
}

current_user = {}

@eel.expose
def login(username, password):
    user = USERS.get(username)
    if user and user["password"] == password:
        global current_user
        current_user = {
            "nama": user["nama"],
            "username": username,
            "foto": user["foto"]
        }
        return True
    return False

@eel.expose
def get_user():
    return current_user

def start_app():
    # Mengarahkan ke file login yang ada di dalam folder templates
    eel.start('login.html', size=(800, 600))

if __name__ == "__main__":
    start_app()