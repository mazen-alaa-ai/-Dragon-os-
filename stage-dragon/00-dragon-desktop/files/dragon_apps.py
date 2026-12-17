#!/usr/bin/env python3
import sys
import os
import json
import urllib.request
import urllib.parse
import subprocess
import threading
import datetime
import tkinter as tk
from tkinter import scrolledtext, filedialog

THEME_BG = "#120A0C"
THEME_PANEL = "#1E1013"
THEME_ACCENT = "#E63917"
THEME_EMBER = "#FF8C1A"
THEME_FG = "#F8ECE8"

def run_fire_ai():
    root = tk.Tk()
    root.title("Fire AI - Free Unlimited Dragon OS Assistant")
    root.geometry("640x460")
    root.configure(bg=THEME_BG)

    last_ai_reply = {"text": ""}

    header = tk.Frame(root, bg=THEME_PANEL, height=44)
    header.pack(fill="x")
    tk.Label(header, text="🔥 FIRE AI (FREE KEYLESS MODE)", bg=THEME_PANEL, fg=THEME_EMBER, font=("Sans", 11, "bold")).pack(side="left", padx=12, pady=8)

    def save_to_file():
        content = last_ai_reply["text"]
        if not content:
            return
        default_name = f"fire_ai_{datetime.datetime.now().strftime('%H%M%S')}.txt"
        filepath = filedialog.asksaveasfilename(
            initialdir=os.path.expanduser("~/Desktop"),
            initialfile=default_name,
            title="Save Fire AI Output to File",
            filetypes=[("All Files", "*.*"), ("Text Files", "*.txt"), ("Python Scripts", "*.py"), ("Markdown", "*.md")]
        )
        if filepath:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            append_msg("System", f"Saved output to {filepath}")

    tk.Button(header, text="💾 Save Reply to File", bg=THEME_ACCENT, fg="white", relief="flat", padx=10, command=save_to_file).pack(side="right", padx=12, pady=8)

    chat_box = scrolledtext.ScrolledText(root, bg=THEME_BG, fg=THEME_FG, font=("Sans", 10), wrap="word", relief="flat")
    chat_box.pack(fill="both", expand=True, padx=10, pady=8)
    chat_box.insert("end", "Fire AI: Ready! Ask me anything, write code/documents, or type 'status' for offline Pi Zero WH stats.\n\n")
    chat_box.config(state="disabled")

    bottom = tk.Frame(root, bg=THEME_PANEL)
    bottom.pack(fill="x", padx=10, pady=8)
    prompt_entry = tk.Entry(bottom, bg=THEME_BG, fg=THEME_FG, font=("Sans", 10), insertbackground=THEME_FG)
    prompt_entry.pack(side="left", fill="x", expand=True, padx=(4, 8), ipady=5)

    def append_msg(sender, text):
        chat_box.config(state="normal")
        chat_box.insert("end", f"{sender}: {text}\n\n")
        chat_box.see("end")
        chat_box.config(state="disabled")

    def query_free_ai(prompt):
        low = prompt.lower().strip()
        if low in ("status", "temp", "wifi", "ram", "help"):
            try:
                temp = subprocess.check_output(["vcgencmd", "measure_temp"]).decode().strip()
            except Exception:
                temp = "temp=N/A"
            mem = subprocess.check_output(["free", "-m"]).decode().splitlines()[1]
            ip = subprocess.check_output(["hostname", "-I"]).decode().strip() or "Not connected"
            reply = f"CPU {temp} | Wi-Fi IP: {ip} | Memory: {mem}"
            last_ai_reply["text"] = reply
            append_msg("Fire AI (Local Engine)", reply)
            return

        try:
            sys_inst = urllib.parse.quote("You are Fire AI built into Dragon OS on a Raspberry Pi Zero WH. Be helpful, concise, and clear.")
            encoded_prompt = urllib.parse.quote(prompt)
            url = f"https://pollinations.ai{encoded_prompt}?system={sys_inst}"
            req = urllib.request.Request(url, headers={"User-Agent": "DragonOS-FireAI/1.0"})
            with urllib.request.urlopen(req, timeout=25) as resp:
                reply = resp.read().decode("utf-8").strip()
                last_ai_reply["text"] = reply
                append_msg("Fire AI", reply)
        except Exception as e:
            append_msg("Fire AI (Offline Fallback)", f"Could not reach free AI cloud ({e}). Check Wi-Fi or type 'status'.")

    def send_prompt(event=None):
        text = prompt_entry.get().strip()
        if not text:
            return
        prompt_entry.delete(0, "end")
        append_msg("You", text)
        threading.Thread(target=query_free_ai, args=(text,), daemon=True).start()

    prompt_entry.bind("<Return>", send_prompt)
    tk.Button(bottom, text="Send", bg=THEME_ACCENT, fg="white", relief="flat", padx=14, command=send_prompt).pack(side="right")
    root.mainloop()

def run_dragon_store():
    root = tk.Tk()
    root.title("Dragon Store - ARMv6 Compatible Apps")
    root.geometry("600x430")
    root.configure(bg=THEME_BG)

    header = tk.Frame(root, bg=THEME_PANEL, height=44)
    header.pack(fill="x")
    tk.Label(header, text="🐉 DRAGON STORE (Pi Zero WH Edition)", bg=THEME_PANEL, fg=THEME_EMBER, font=("Sans", 12, "bold")).pack(side="left", padx=12, pady=8)

    status_lbl = tk.Label(root, text="Select a lightweight ARMv6 app to install:", bg=THEME_BG, fg=THEME_FG)
    status_lbl.pack(anchor="w", padx=14, pady=6)

    apps = [
        ("VLC Media Player", "vlc", "Lightweight audio & video playback"),
        (
