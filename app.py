from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

saved_links = []

@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    incoming_msg = request.values.get("Body", "")

    resp = MessagingResponse()
    msg = resp.message()

    if "instagram.com" in incoming_msg:
        saved_links.append(incoming_msg)
        msg.body("📌 Link saved successfully!")
    else:
        msg.body("Send an Instagram link to save it!")

    return str(resp)

if __name__ == "__main__":
    app.run(port=5000, debug=True)