import tkinter as tk
from tkinter import messagebox
import os
import sys
import shutil
import yt_dlp

# ==========================================
# 1. 释放 ffmpeg
# ==========================================
def prepare_ffmpeg():
    exe_dir = os.path.dirname(sys.executable)
    ffmpeg = os.path.join(exe_dir, "ffmpeg.exe")

    if not os.path.exists(ffmpeg):
        try:
            src = os.path.join(sys._MEIPASS, "ffmpeg.exe")
            shutil.copy(src, ffmpeg)
        except Exception:
            messagebox.showerror(
                "初始化失败",
                "无法释放 ffmpeg。\n请关闭杀毒软件后重试。"
            )
            sys.exit(1)

    return ffmpeg

ffmpeg_exe = prepare_ffmpeg()

# ==========================================
# 2. 下载（用 yt-dlp Python API）
# ==========================================
def download():
    url = entry.get().strip()
    if not url:
        messagebox.showwarning("提示", "请输入 B站链接")
        return

    save_dir = os.path.join(os.path.expanduser("~"), "Downloads")

    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl": f"{save_dir}/%(title)s.%(ext)s",
        "quiet": True,
        "ffmpeg_location": os.path.dirname(ffmpeg_exe),
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        messagebox.showinfo("完成", f"视频已保存到：\n{save_dir}")
    except Exception as e:
        messagebox.showerror("错误", str(e))

# ==========================================
# 3. GUI
# ==========================================
root = tk.Tk()
root.title("B站视频下载器")
root.geometry("420x140")
root.resizable(False, False)

tk.Label(root, text="B站视频链接：").pack(pady=5)
entry = tk.Entry(root, width=55)
entry.pack()

tk.Button(root, text="开始下载", command=download).pack(pady=8)

root.mainloop()
