import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox

class MP3toMP4Converter:
    def __init__(self, master):
        self.master = master
        self.master.title('MP3 to MP4 Converter')
        self.master.geometry('400x200')

        self.label = tk.Label(master, text='Select MP3 file:')
        self.label.pack(pady=10)

        self.select_button = tk.Button(master, text='Browse', command=self.browse_mp3)
        self.select_button.pack(pady=10)

        self.convert_button = tk.Button(master, text='Convert to MP4', command=self.convert_to_mp4)
        self.convert_button.pack(pady=20)

    def browse_mp3(self):
        self.mp3_file = filedialog.askopenfilename(filetypes=[('MP3 Files', '*.mp3')])

    def convert_to_mp4(self):
        if not hasattr(self, 'mp3_file'):
            messagebox.showerror('Error', 'Please select an MP3 file first!')
            return
        mp4_file = self.mp3_file.rsplit('.', 1)[0] + '.mp4'
        command = f'ffmpeg -i "{self.mp3_file}" "{mp4_file}"'

        try:
            subprocess.run(command, shell=True, check=True)
            messagebox.showinfo('Success', f'File converted to {mp4_file}')
        except subprocess.CalledProcessError:
            messagebox.showerror('Error', 'Failed to convert file.')

if __name__ == '__main__':
    root = tk.Tk()
    app = MP3toMP4Converter(root)
    root.mainloop()