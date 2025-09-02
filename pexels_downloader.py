import tkinter as tk
from tkinter import ttk, messagebox
import requests
import os
import threading
import webbrowser
from PIL import Image, ImageTk
import time

# --- Function to open URL in browser ---
def open_link(url):
    webbrowser.open(url)

# --- Function to download the image ---
def download_image():
    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Warning", "Please enter an image URL!")
        return

    if not (url.startswith("http://") or url.startswith("https://")):
        messagebox.showerror("Error", "Invalid URL! Please enter a valid image link.")
        return

    def run_download():
        try:
            response = requests.get(url, stream=True)
            response.raise_for_status()

            # Extract filename from URL
            filename = os.path.basename(url.split("?")[0])
            if not filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
                filename += ".jpg"

            filepath = os.path.join(os.getcwd(), filename)

            with open(filepath, 'wb') as file:
                for chunk in response.iter_content(1024):
                    file.write(chunk)

            # Update progress and status
            progress_bar['value'] = 100
            status_label.config(text=f"Downloaded: {filename}")
            messagebox.showinfo("Success", f"Image downloaded successfully!\nSaved as: {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Download failed!\n{str(e)}")
        finally:
            download_btn.config(state="normal")
            progress_bar['value'] = 0

    # Disable button during download
    download_btn.config(state="disabled")
    progress_bar['value'] = 0
    status_label.config(text="Downloading...")
    threading.Thread(target=run_download, daemon=True).start()

# --- Hacker-style animation ---
def hacker_animation():
    chars = "█▓▒░█▓█ █░▒▓█ █▓█░▒ █▒▓█░ █░▒▓ █▓▒░ █▓▒░█ ▓▒░█▓ █░▒▓█"
    text = ""
    for i in range(50):
        text += chars[i % len(chars)]
        animation_label.config(text=text)
        time.sleep(0.1)

# --- Create GUI Window ---
root = tk.Tk()
root.title("darkboss1bd - Pexels Image Downloader")
root.geometry("700x500")
root.resizable(False, False)
root.configure(bg="#0e0e0e")

# --- Hacker Animation Label ---
animation_label = tk.Label(
    root,
    text="",
    font=("Courier", 10),
    fg="#00ff00",
    bg="#0e0e0e",
    justify="left",
    anchor="nw"
)
animation_label.pack(pady=10, padx=10, anchor="w")

# --- Banner Frame ---
banner_frame = tk.Frame(root, bg="#006400", height=60)
banner_frame.pack(fill="x")
banner_frame.pack_propagate(False)

banner_label = tk.Label(
    banner_frame,
    text="🔥 darkboss1bd 🔥",
    font=("Arial Black", 20),
    fg="white",
    bg="#006400"
)
banner_label.pack(pady=10)

# --- Instructions ---
tk.Label(
    root,
    text="Enter Direct Pexels Image URL to Download",
    font=("Helvetica", 12),
    fg="lightgray",
    bg="#0e0e0e"
).pack(pady=10)

# --- URL Input Field ---
url_frame = tk.Frame(root, bg="#0e0e0e")
url_frame.pack(pady=10, fill="x", padx=50)

tk.Label(url_frame, text="Image URL:", font=("Helvetica", 10), fg="white", bg="#0e0e0e").pack(anchor="w")
url_entry = tk.Entry(url_frame, width=60, font=("Helvetica", 11), bg="#1e1e1e", fg="white", insertbackground="white")
url_entry.pack(pady=5, ipady=5)

# --- Download Button ---
download_btn = tk.Button(
    root,
    text="📥 Download Image",
    font=("Helvetica", 12, "bold"),
    bg="#006400",
    fg="white",
    activebackground="#004d00",
    command=download_image
)
download_btn.pack(pady=15)

# --- Progress Bar ---
progress_bar = ttk.Progressbar(root, orient="horizontal", length=500, mode="determinate")
progress_bar.pack(pady=5)
progress_bar['value'] = 0

status_label = tk.Label(root, text="", font=("Helvetica", 10), fg="#00ff00", bg="#0e0e0e")
status_label.pack(pady=5)

# --- Info Frame with Clickable Links ---
info_frame = tk.Frame(root, bg="#111111", bd=2, relief="ridge")
info_frame.pack(pady=20, padx=40, fill="x")

tk.Label(info_frame, text="👤 My Information:", font=("Helvetica", 11, "bold"), fg="cyan", bg="#111111").pack(pady=5)

# Telegram Link
tg_btn = tk.Label(info_frame, text="Telegram: @darkvaiadmin", font=("Helvetica", 10), fg="lightblue", bg="#111111", cursor="hand2")
tg_btn.pack(pady=2)
tg_btn.bind("<Button-1>", lambda e: open_link("https://t.me/darkvaiadmin"))

# Website Link
web_btn = tk.Label(info_frame, text="Website: https://serialkey.top/", font=("Helvetica", 10), fg="lightblue", bg="#111111", cursor="hand2")
web_btn.pack(pady=2)
web_btn.bind("<Button-1>", lambda e: open_link("https://serialkey.top/"))

# --- Start Hacker Animation in Background ---
threading.Thread(target=hacker_animation, daemon=True).start()

# --- Run the Application ---
root.mainloop()