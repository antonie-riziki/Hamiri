import os
import sys
from flask import Flask, request

from dotenv import load_dotenv

sys.path.insert(1, '/ussd_response')

from ussd_response.sms_resposne import send_message

app = Flask(__name__)

@app.route("/ussd", methods=['POST'])
def ussd():

    session_id   = request.values.get("sessionId", None)
    serviceCode  = request.values.get("serviceCode", None)
    phone_number = request.values.get("phoneNumber", None)
    text         = request.values.get("text", "")

    # ---------------- INIT SCREEN ----------------
    if text == '':
        response  = "CON Welcome to Hamiri Ke\n"
        response += "Choose Language\n"
        response += "1. Kiswahili\n"
        response += "2. English\n"
        response += "3. Sheng\n"
        response += "4. Local Language\n"


    # ---------------- LANGUAGE OPTIONS ----------------
    elif text == '4':

        response  = "CON Select Local Language\n"
        response += "1. Kikuyu\n"
        response += "2. Luo\n"
        response += "3. Kalenjin\n"
        response += "4. Luhya\n"
        response += "5. Kamba\n"


    # ---------------- MAIN MENU ----------------
    elif text in ['1','2','3','4*1','4*2','4*3','4*4','4*5']:

        response  = "CON Hamiri Ke\n"
        response += "1. Report Campaign Spending\n"
        response += "2. See Spending Trends\n"
        response += "3. Learn Your Rights\n"
        response += "4. About Hamiri Ke\n"
        response += "0. Exit\n"


    # ---------------- REPORT CAMPAIGN SPENDING ----------------
    elif text.endswith('*1'):

        response  = "CON Where did you see campaign spending?\n"
        response += "1. Rally/Event\n"
        response += "2. Handouts / Cash\n"
        response += "3. Transport\n"
        response += "4. Posters/Billboards\n"
        response += "5. Food / Gifts\n"
        response += "6. Other\n"


    # ---------------- LOCATION - COUNTY ----------------
    elif text.count('*') == 2 and text.split('*')[1] == '1':

        response  = "CON Select your County\n"
        response += "1. Nairobi\n"
        response += "2. Kiambu\n"
        response += "3. Nakuru\n"
        response += "4. Kisumu\n"
        response += "5. Mombasa\n"
        response += "6. Other\n"


    # ---------------- WARD ENTRY ----------------
    elif text.count('*') == 3 and text.split('*')[1] == '1':

        response = "CON Enter Ward Code or Ward Name"


    # ---------------- CANDIDATE TYPE ----------------
    elif text.count('*') == 4 and text.split('*')[1] == '1':

        response  = "CON Who organized the spending?\n"
        response += "1. Presidential Candidate\n"
        response += "2. Governor Candidate\n"
        response += "3. MP Candidate\n"
        response += "4. MCA Candidate\n"
        response += "5. Party Event\n"
        response += "6. Not Sure\n"


    # ---------------- CANDIDATE NAME ----------------
    elif text.count('*') == 5 and text.split('*')[1] == '1':

        response = "CON Enter candidate or party name"


    # ---------------- ESTIMATED SPENDING ----------------
    elif text.count('*') == 6 and text.split('*')[1] == '1':

        response  = "CON Estimated spending?\n"
        response += "1. Below 10,000 KES\n"
        response += "2. 10K – 50K\n"
        response += "3. 50K – 200K\n"
        response += "4. 200K – 1M\n"
        response += "5. Above 1M\n"


    # ---------------- EVIDENCE TYPE ----------------
    elif text.count('*') == 7 and text.split('*')[1] == '1':

        response  = "CON Evidence seen?\n"
        response += "1. Cash distribution\n"
        response += "2. Food or goods\n"
        response += "3. Paid transport\n"
        response += "4. Stage/sound setup\n"
        response += "5. Posters/banners\n"
        response += "6. Other\n"


    # ---------------- CROWD SIZE ----------------
    elif text.count('*') == 8 and text.split('*')[1] == '1':

        response  = "CON Crowd size?\n"
        response += "1. Below 50\n"
        response += "2. 50 – 200\n"
        response += "3. 200 – 1000\n"
        response += "4. 1000+\n"


    # ---------------- OPTIONAL COMMENT ----------------
    elif text.count('*') == 9 and text.split('*')[1] == '1':

        response = "CON Add short comment (optional)"


    # ---------------- SUBMISSION CONFIRMATION ----------------
    elif text.count('*') == 10 and text.split('*')[1] == '1':

        report_id = "84721"

        send_message(
            phone_number,
            "Thanks for reporting. Send photos via WhatsApp: 0700 XXX XXX"
        )

        response  = "END Thank you.\n"
        response += "Your anonymous report helps track campaign spending.\n"
        response += f"Report ID: {report_id}"


    # ---------------- SEE SPENDING TRENDS ----------------
    elif text.endswith('*2'):

        response = "END View spending trends at www.hamirike.org/trends"


    # ---------------- LEARN RIGHTS ----------------
    elif text.endswith('*3'):

        send_message(
            phone_number,
            "Know your rights: Campaign bribery is illegal. Report suspicious spending."
        )

        response = "END You will receive an SMS with your rights."


    # ---------------- ABOUT ----------------
    elif text.endswith('*4'):

        response  = "END Hamiri Ke helps citizens track campaign spending\n"
        response += "and improve election transparency."


    else:
        response = "END Invalid input. Please try again."

    return response


if __name__ == '__main__':
    app.run(debug=True, port=8000)