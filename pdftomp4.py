#!/usr/bin/env python3
"""
PDF to MP4 Video Converter
Converts each PDF page to an image and creates an MP4 video
Each page displays for 5 seconds
"""

import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
from pdf2image import convert_from_path
import cv2
import numpy as np
from tqdm import tqdm


def pdf_to_mp4(
    pdf_path,
    output_path="output.mp4",
    seconds_per_page=5,
    fps=30,
    resolution=(1920, 1080),
):
    """
    Convert PDF to MP4 video


    Args:
        pdf_path: Path to PDF file
        output_path: Output MP4 file path
        seconds_per_page: How long each page displays (default: 5 seconds)
        fps: Frames per second (default: 30)
        resolution: Video resolution as (width, height) (default: 1920x1080)
    """

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    try:
        images = convert_from_path(pdf_path, dpi=150)
    except Exception as exc:
        message = (
            "Unable to convert PDF. Poppler is required by pdf2image.\n"
            "Please install Poppler and add its bin folder to your PATH.\n\n"
            "Download Windows Poppler binaries from: "
            "https://github.com/oschwartz10612/poppler-windows/releases"
        )
        if hasattr(exc, "__str__") and "Unable to get page count" in str(exc):
            raise RuntimeError(message) from exc
        raise RuntimeError(f"Error converting PDF: {exc}\n\n{message}") from exc

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_path, fourcc, fps, resolution)

    total_frames = len(images) * fps * seconds_per_page
    frame_count = 0

    with tqdm(total=total_frames, desc="Rendering frames") as pbar:
        for image in images:
            image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            resized_image = cv2.resize(image_cv, resolution)

            for _ in range(fps * seconds_per_page):
                out.write(resized_image)
                frame_count += 1
                pbar.update(1)

    out.release()
    return {
        "output_path": output_path,
        "page_count": len(images),
        "duration_seconds": len(images) * seconds_per_page,
        "frame_count": frame_count,
    }


def create_gui():
    root = tk.Tk()
    root.title("PDF to MP4 Converter")
    root.geometry("520x260")
    root.resizable(False, False)

    pdf_path_var = tk.StringVar()
    output_path_var = tk.StringVar(value="output.mp4")
    status_var = tk.StringVar(value="Choose a PDF and press Convert")

    def choose_pdf():
        path = filedialog.askopenfilename(
            title="Select a PDF file", filetypes=[("PDF files", "*.pdf")]
        )
        if path:
            pdf_path_var.set(path)

    def choose_output():
        path = filedialog.asksaveasfilename(
            defaultextension=".mp4",
            filetypes=[("MP4 video", "*.mp4")],
            title="Save MP4 as",
            initialfile="output.mp4",
        )
        if path:
            output_path_var.set(path)

    def enable_controls(enabled: bool):
        state = tk.NORMAL if enabled else tk.DISABLED
        browse_pdf_button.config(state=state)
        browse_output_button.config(state=state)
        convert_button.config(state=state)

    def on_complete(result):
        enable_controls(True)
        status_var.set(f"Done: {result['output_path']}")
        messagebox.showinfo(
            "Conversion Complete",
            f"Video created successfully:\n{result['output_path']}\n"
            f"Pages: {result['page_count']}\n"
            f"Duration: {result['duration_seconds']} seconds",
        )

    def on_error(error):
        enable_controls(True)
        status_var.set("Conversion failed")
        messagebox.showerror("Error", str(error))

    def convert_pdf():
        pdf_path = pdf_path_var.get().strip()
        output_path = output_path_var.get().strip() or "output.mp4"

        if not pdf_path:
            messagebox.showwarning("Missing PDF", "Please choose a PDF file first.")
            return

        enable_controls(False)
        status_var.set("Converting... Please wait.")

        def worker():
            try:
                result = pdf_to_mp4(pdf_path, output_path)
                root.after(0, on_complete, result)
            except Exception as exc:
                root.after(0, on_error, exc)

        threading.Thread(target=worker, daemon=True).start()

    tk.Label(root, text="PDF to MP4 Converter", font=("Segoe UI", 16, "bold")).pack(
        pady=(12, 6)
    )

    frame = tk.Frame(root)
    frame.pack(padx=16, pady=8, fill=tk.X)

    tk.Label(frame, text="PDF file:", width=12, anchor="w").grid(
        row=0, column=0, sticky="w"
    )
    tk.Entry(frame, textvariable=pdf_path_var, width=40).grid(
        row=0, column=1, padx=(0, 8), sticky="w"
    )
    browse_pdf_button = tk.Button(frame, text="Browse…", width=10, command=choose_pdf)
    browse_pdf_button.grid(row=0, column=2)

    tk.Label(frame, text="Output MP4:", width=12, anchor="w").grid(
        row=1, column=0, sticky="w", pady=(8, 0)
    )
    tk.Entry(frame, textvariable=output_path_var, width=40).grid(
        row=1, column=1, padx=(0, 8), sticky="w", pady=(8, 0)
    )
    browse_output_button = tk.Button(
        frame, text="Save As…", width=10, command=choose_output
    )
    browse_output_button.grid(row=1, column=2, pady=(8, 0))

    convert_button = tk.Button(
        root, text="Convert to MP4", width=30, command=convert_pdf
    )
    convert_button.pack(pady=(12, 8))

    status_label = tk.Label(root, textvariable=status_var, anchor="w")
    status_label.pack(fill=tk.X, padx=16)

    tk.Label(
        root, text="Note: Install Poppler and add its bin folder to PATH.", fg="gray"
    ).pack(pady=(8, 0))

    root.mainloop()


if __name__ == "__main__":
    create_gui()
