# Stan or Scam? - a ticket scam checker for fans
# Christian Greene
# IS 3020 Application Development I, Kennesaw State University

import os

# find files in the same folder as this program, even if it is run from somewhere else
FOLDER = os.path.dirname(os.path.abspath(__file__))


def load_red_flags(filename):
    # reads red_flags.txt into a list of [phrase, points, reason]
    red_flags = []
    flag_file = open(os.path.join(FOLDER, filename), "r")
    line = flag_file.readline()
    while line:
        line = line.strip()
        # skip blank lines and comment lines that start with #
        if line != "" and not line.startswith("#"):
            parts = line.split("|")
            if len(parts) == 3:
                red_flags.append([parts[0].lower(), int(parts[1]), parts[2]])
        line = flag_file.readline()
    flag_file.close()
    return red_flags


def check_message(message, red_flags):
    # adds up points for every red flag phrase found in the message
    score = 0
    reasons = []
    message = message.lower()
    for flag in red_flags:
        phrase = flag[0]
        points = flag[1]
        reason = flag[2]
        # only count each reason once (like "cash app" and "cashapp")
        if phrase in message and reason not in reasons:
            score = score + points
            reasons.append(reason)
    return score, reasons


def to_dollars(price_text):
    # turns text like "$1,250.00" into 1250, or -1 if it isn't a price
    price_text = price_text.replace("$", "").replace(",", "").strip()
    if "." in price_text:
        price_text = price_text.split(".")[0]
    if price_text.isdigit():
        return int(price_text)
    return -1


def check_price(price, face_value):
    # a price under half of face value is too good to be true
    if price > 0 and face_value > 0 and price < face_value / 2:
        return 3, "The price is less than half of face value, which is too good to be true."
    return 0, ""


def get_verdict(score):
    if score >= 6:
        return "Scam"
    elif score >= 3:
        return "Suspicious"
    else:
        return "Stan"


def check_post(message, price, face_value, red_flags):
    # runs every check and returns the score, verdict, and reasons
    score, reasons = check_message(message, red_flags)
    price_points, price_reason = check_price(price, face_value)
    if price_points > 0:
        score = score + price_points
        reasons.append(price_reason)
    return score, get_verdict(score), reasons


def print_result(score, verdict, reasons):
    print()
    print("Verdict:", verdict, "(risk score " + str(score) + ")")
    if len(reasons) == 0:
        print("No red flags found. Still buy through official sellers when you can!")
    else:
        print("Red flags found:")
        for reason in reasons:
            print(" -", reason)
    if verdict != "Stan":
        print("Next steps: don't send money yet. Buy through official resale like Ticketmaster,")
        print("pay with a credit card, and report scams at https://reportfraud.ftc.gov")
    print()


# program flow
print("Welcome to Stan or Scam? 🚨")
print("Paste a ticket seller's post or DM and I'll check it for scam red flags.")
print()
red_flags = load_red_flags("red_flags.txt")

while True:
    message = input("Paste the seller's message (or type quit): ")
    if message.lower().strip() == "quit":
        break
    elif message.strip() == "":
        print("Please paste a message first.")
    else:
        price = to_dollars(input("Asking price per ticket (press Enter to skip): "))
        face_value = to_dollars(input("Face value per ticket (press Enter to skip): "))
        score, verdict, reasons = check_post(message, price, face_value, red_flags)
        print_result(score, verdict, reasons)

print("Goodbye! Stay safe out there.")
