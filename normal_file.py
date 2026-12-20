import os
import subprocess
import sys

GIF_NAME = "cat.gif"
ICON_NAME = "icon.ico"
EXE_NAME = "NormalFile"
WINDOW_TITLE = "wowsers you cant close this"
ALWAYS_ON_TOP = True


def resource_path(name):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)


def play():
    import tkinter as tk
    from PIL import Image, ImageSequence, ImageTk

    root = tk.Tk()
    root.title(WINDOW_TITLE)
    root.resizable(False, False)
    if ALWAYS_ON_TOP:
        root.attributes("-topmost", True)

    try:
        root.iconbitmap(resource_path(ICON_NAME))
    except Exception:
        pass

    root.protocol("WM_DELETE_WINDOW", lambda: None)

    gif = Image.open(resource_path(GIF_NAME))

    frames, delays = [], []
    for frame in ImageSequence.Iterator(gif):
        frames.append(ImageTk.PhotoImage(frame.convert("RGBA")))
        delays.append(max(frame.info.get("duration", 100), 20))

    label = tk.Label(root, bd=0)
    label.pack()

    def animate(i=0):
        label.configure(image=frames[i])
        root.after(delays[i], animate, (i + 1) % len(frames))

    animate()
    root.mainloop()


def build():
    here = os.path.dirname(os.path.abspath(__file__))
    gif_path = os.path.join(here, GIF_NAME)
    if not os.path.exists(gif_path):
        sys.exit(1)

    cmd = [
        sys.executable, "-m", "PyInstaller",
        os.path.abspath(__file__),
        "--onefile",
        "--noconsole",
        "--clean",
        "--name", EXE_NAME,
        "--add-data", f"{gif_path}{os.pathsep}.",
    ]

    icon_path = os.path.join(here, ICON_NAME)
    if os.path.exists(icon_path):
        cmd += [
            "--icon", icon_path,
            "--add-data", f"{icon_path}{os.pathsep}.",
        ]

    subprocess.check_call(cmd, cwd=here)


if __name__ == "__main__":
    if "--build" in sys.argv:
        build()
    else:
        play()
