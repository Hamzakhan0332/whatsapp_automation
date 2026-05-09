import tkinter as tk
from tkinter import scrolledtext, messagebox
import requests
import json
import os
import xml.etree.ElementTree as ET

WEBHOOK_URL = "http://localhost:5000/whatsapp"
LOG_FILE = "whatsapp_log.json"

def send_message():
    sender = sender_entry.get().strip()
    message = message_entry.get().strip()
    
    if not sender or not message:
        messagebox.showwarning("Input Error", "Please provide both sender number and message.")
        return
        
    data = {
        "From": sender,
        "Body": message
    }
    
    try:
        response = requests.post(WEBHOOK_URL, data=data)
        
        # Display user message
        chat_display.config(state=tk.NORMAL)
        chat_display.insert(tk.END, f"You ({sender}): {message}\n", "user")
        
        # Parse Twilio XML response
        try:
            root = ET.fromstring(response.text)
            reply_text = root.find('.//Message').text
        except Exception:
            reply_text = "Received non-XML or invalid response."
            
        chat_display.insert(tk.END, f"Bot: {reply_text}\n\n", "bot")
        chat_display.config(state=tk.DISABLED)
        chat_display.yview(tk.END)
        
        message_entry.delete(0, tk.END)
    except requests.exceptions.ConnectionError:
        messagebox.showerror("Connection Error", "Could not connect to the webhook. Make sure the Flask app is running.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def view_logs():
    if not os.path.exists(LOG_FILE):
        messagebox.showinfo("Logs", "No logs found yet.")
        return
        
    with open(LOG_FILE, "r") as f:
        try:
            logs = json.load(f)
        except json.JSONDecodeError:
            logs = []
            
    log_window = tk.Toplevel(root)
    log_window.title("Conversation Logs")
    log_window.geometry("500x400")
    
    log_display = scrolledtext.ScrolledText(log_window, wrap=tk.WORD, font=("Arial", 10))
    log_display.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
    
    for entry in logs:
        log_display.insert(tk.END, f"Time: {entry.get('timestamp')}\n", "time")
        log_display.insert(tk.END, f"Sender: {entry.get('sender')}\n", "sender")
        log_display.insert(tk.END, f"Message: {entry.get('message')}\n", "msg")
        log_display.insert(tk.END, f"Response: {entry.get('response')}\n", "resp")
        log_display.insert(tk.END, "-"*40 + "\n")
        
    log_display.tag_config("time", foreground="gray")
    log_display.tag_config("sender", foreground="blue")
    log_display.tag_config("msg", foreground="black")
    log_display.tag_config("resp", foreground="green")
    log_display.config(state=tk.DISABLED)

# GUI Setup
root = tk.Tk()
root.title("WhatsApp Bot Local Tester")
root.geometry("550x600")
root.configure(padx=20, pady=20)

# Sender Input
tk.Label(root, text="Sender Number (e.g. whatsapp:+14155238886):", font=("Arial", 10, "bold")).pack(anchor=tk.W)
sender_entry = tk.Entry(root, font=("Arial", 12))
sender_entry.insert(0, "whatsapp:+14155238886")
sender_entry.pack(pady=(0, 15), fill=tk.X)

# Chat Display
tk.Label(root, text="Conversation:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=15, font=("Arial", 11))
chat_display.pack(pady=(0, 15), fill=tk.BOTH, expand=True)
chat_display.tag_config("user", foreground="blue")
chat_display.tag_config("bot", foreground="green")
chat_display.config(state=tk.DISABLED)

# Message Input
tk.Label(root, text="Message:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
message_entry = tk.Entry(root, font=("Arial", 12))
message_entry.pack(pady=(0, 15), fill=tk.X)
message_entry.bind("<Return>", lambda event: send_message())

# Buttons Frame
btn_frame = tk.Frame(root)
btn_frame.pack(fill=tk.X)

send_btn = tk.Button(btn_frame, text="Send Message", command=send_message, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), padx=10, pady=5)
send_btn.pack(side=tk.LEFT)

log_btn = tk.Button(btn_frame, text="View Logs", command=view_logs, bg="#2196F3", fg="white", font=("Arial", 10, "bold"), padx=10, pady=5)
log_btn.pack(side=tk.RIGHT)

if __name__ == "__main__":
    root.mainloop()
