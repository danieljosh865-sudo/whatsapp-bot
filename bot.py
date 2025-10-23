from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    incoming_msg = request.form.get("Body").lower().strip()
    resp = MessagingResponse()
    msg = resp.message()

    # Simple menu
    if incoming_msg in ["hi", "hello", "start"]:
        msg.body(
            "👋 Welcome to *EIR WhatsApp Bot*!\n\n"
            "Choose an option:\n"
            "1️⃣ Check Wallet Balance\n"
            "2️⃣ Current Rates\n"
            "3️⃣ Contact Support\n"
            "Type the number of your choice."
        )

    elif incoming_msg == "1":
        # Demo wallet balance (you can later plug in APIs like TronScan, BscScan, etc.)
        msg.body(
            "Here are your assets ✅\n\n"
            "Wallet type 💲: USDT\n"
            "Balance 💰: 55.00\n"
            "Network 📜: TRON\n\n"
            "Wallet type 💲: USDT\n"
            "Balance 💰: 0.9962\n"
            "Network 📜: BSC"
        )

    elif incoming_msg == "2":
        msg.body(
            "💱 Current Exchange Rates\n\n"
            "1 USDT = ₦1,488\n"
            "1 BTC = ₦96,000,000\n"
            "1 ETH = ₦5,600,000\n"
        )

    elif incoming_msg == "3":
        msg.body(
            "☎️ Contact Support\n\n"
            "📧 Email: support@eir.ng\n"
            "📱 Phone: +234 701 477 3370\n"
        )

    else:
        msg.body("❌ I didn’t understand that. Please type *hi* to start again.")

    return str(resp)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
