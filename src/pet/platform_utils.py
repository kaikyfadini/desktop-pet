import os
import subprocess
import sys

def open_folder(path):
    path = str(path)
    if sys.platform.startswith("win"):
        os.startfile(path)
    elif sys.platform == "darwin":
        subprocess.run(["open", path], check=False)
    else: 
        subprocess.run(["xdg-open", path], check = False)