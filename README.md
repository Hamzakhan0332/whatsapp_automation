# WhatsApp Bot Automation

A simple, local-first WhatsApp bot built using Python, Flask, and the Twilio API. It features an automated FAQ responder and comes with a built-in desktop frontend tester so you can simulate and test messages before ever hooking it up to Twilio.

## Features
- **Auto-responder:** Uses a lightweight FAQ system to automatically reply to user inquiries (pricing, contact, services, etc.).
- **Conversation Logging:** Automatically saves all inbound and outbound messages to a local JSON log file (`whatsapp_log.json`).
- **Local Desktop Tester:** A built-in Tkinter frontend UI that allows you to simulate WhatsApp POST requests and view bot responses immediately—no ngrok or Twilio account required for local testing!
- **Twilio Ready:** Structured to seamlessly plug into Twilio's WhatsApp Sandbox when you're ready to go live.

---

## 🛠 Prerequisites
- **Python 3.8+** installed on your machine.
- Optional: A [Twilio Account](https://www.twilio.com/) (if you want to test with a real WhatsApp number).

---

## 🚀 Setup & Installation

**1. Clone or download the repository** to your local machine.

**2. Open a terminal and navigate to the project directory:**
```powershell
cd "path\to\whatsapp auto"
```

**3. Create a Virtual Environment:**
```powershell
python -m venv venv
```

**4. Activate the Virtual Environment:**
* **Windows:**
  ```powershell
  .\venv\Scripts\activate
  ```
* **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

**5. Install Dependencies:**
```powershell
pip install -r requirements.txt
```

**6. Setup Environment Variables:**
Open the `.env` file in the root directory and add your Twilio credentials. (You can skip real credentials if you're only testing locally).
```env
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

---

## 🧪 Testing Locally (Without Twilio)

You can run the bot and interact with it completely offline using the provided `frontend.py` Desktop UI.

**Step 1: Start the Backend Server**
Open a terminal, activate your virtual environment, and run:
```powershell
python whatsapp_automation.py
```
*(The Flask server will start on `http://127.0.0.1:5000`)*

**Step 2: Start the Desktop Tester**
Open a **second** terminal, activate your virtual environment, and run:
```powershell
python frontend.py
```
A window will pop up. Type a message (e.g., `hello`, `price`, `hours`) and click **Send**. The bot will immediately process the request and display the formatted response in the chat window. You can also view historical conversation logs by clicking **View Logs**.

---

## 🌍 Going Live (With Twilio and Ngrok)

To connect this bot to your actual WhatsApp device using Twilio:

**1. Start the Flask App:**
```powershell
python whatsapp_automation.py
```

**2. Expose your local server to the internet using ngrok:**
Open a new terminal and run:
```powershell
ngrok http http://127.0.0.1:5000
```
*Copy the `Forwarding` URL provided by ngrok (e.g., `https://abc123xyz.ngrok.app`).*

**3. Configure Twilio:**
- Go to your Twilio Console -> **Messaging** -> **Try it out** -> **Send a WhatsApp message**.
- Connect to the Sandbox by sending the join code from your phone.
- Go to **Sandbox Settings** and paste your ngrok URL with `/whatsapp` appended into the **"WHEN A MESSAGE COMES IN"** field:
  ```
  https://abc123xyz.ngrok.app/whatsapp
  ```
- **⚠️ CRITICAL:** Ensure that the **"STATUS CALLBACK URL"** field is left **completely blank**. If you paste your ngrok URL there by mistake, Twilio will send delivery receipts that can cause the bot to enter an infinite reply loop.
- Save the settings. Now, any WhatsApp message you send to the Twilio number will hit your Python script!

---

## 📂 Project Structure

- `whatsapp_automation.py`: The main Flask web server and bot logic.
- `frontend.py`: The Tkinter UI for local testing.
- `requirements.txt`: Python package dependencies.
- `.env`: Secret configuration for Twilio keys.
- `whatsapp_log.json`: Auto-generated log of all conversations.

---

## 💬 Built-in FAQ Commands
Try sending these keywords to the bot:
- `hello` / `hi` / `help`
- `services`
- `price`
- `contact`
- `hours`
