#!/usr/bin/env python3
import os, random

WALL_DIR = os.path.expanduser("~/wallpapers")

def set_random_wallpaper():
    files = []
    for root, _, fns in os.walk(WALL_DIR):
        for f in fns:
            if f.lower().endswith((".jpg", ".jpeg", ".png")):
                files.append(os.path.join(root, f))
    if not files:
        print("No wallpapers found in", WALL_DIR)
        return
    choice = random.choice(files)
    # Zorin OS (GNOME-based) wallpaper setter
    os.system(f"gsettings set org.gnome.desktop.background picture-uri 'file://{choice}'")
    os.system(f"gsettings set org.gnome.desktop.background picture-uri-dark 'file://{choice}'")
    print("Wallpaper set to:", choice)

if __name__ == "__main__":
    set_random_wallpaper()
