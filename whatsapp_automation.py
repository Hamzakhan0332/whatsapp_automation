# whatsapp_automation.py
# Using Twilio API for WhatsApp
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import json
import os
from datetime import datetime

app = Flask(__name__)
LOG_FILE = "whatsapp_log.json"

# ─────────────────────────────────────────────
# FAQ Database
# ─────────────────────────────────────────────
FAQ = {
    "hello": "👋 Hello! Welcome to Nexe-Agent. How can I help you?",
    "hi": "👋 Hi there! How can I assist you today?",
    "services": "🚀 We offer AI-powered software solutions including chatbots, automation, and more!",
    "price": "💰 For pricing details, please contact us at nexeagent@gmail.com",
    "contact": "📞 Phone: 03222100121 | 📧 Email: nexeagent@gmail.com",
    "hours": "🕒 We are available Monday-Friday, 9 AM - 6 PM PKT",
    "help": "ℹ️ Available commands: hello, services, price, contact, hours",
}

# ─────────────────────────────────────────────
# Log Conversation
# ─────────────────────────────────────────────
def log_conversation(sender, message, response):
    logs = []
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as f:
                logs = json.load(f)
        except ValueError: # Catch json.JSONDecodeError
            logs = []
    
    logs.append({
        "timestamp": str(datetime.now()),
        "sender": sender,
        "message": message,
        "response": response
    })
    
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)

# ─────────────────────────────────────────────
# Auto-Reply Logic
# ─────────────────────────────────────────────
def get_auto_reply(message):
    message_lower = message.lower().strip()
    
    # Check FAQ
    for keyword, answer in FAQ.items():
        if keyword in message_lower:
            return answer
    
    return "🤖 Sorry, I didn't understand that. Type 'help' to see available options."

# ─────────────────────────────────────────────
# Webhook Route
# ─────────────────────────────────────────────
@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    # Check if this is a status callback from Twilio (e.g., delivered/read receipts)
    if "MessageStatus" in request.values or ("SmsStatus" in request.values and "Body" not in request.values):
        return "", 200

    incoming_msg = request.values.get("Body", "").strip()
    sender = request.values.get("From", "Unknown")
    
    # Ignore empty messages to prevent bot from getting stuck in an infinite reply loop
    if not incoming_msg:
        return "", 200
        
    reply = get_auto_reply(incoming_msg)
    log_conversation(sender, incoming_msg, reply)
    
    resp = MessagingResponse()
    resp.message(reply)
    return str(resp)

if __name__ == "__main__":
    print("WhatsApp Bot Running...")
    app.run(debug=True, port=5000)
