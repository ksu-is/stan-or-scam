# Stan or Scam? - a ticket scam checker for fans
# Christian Greene
# IS 3020 Application Development I, Kennesaw State University

import os
import datetime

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


def load_tour_dates(filename):
    # reads tour_dates.txt into a list of [keywords, tour name, first on-sale date]
    tours = []
    tour_file = open(os.path.join(FOLDER, filename), "r")
    line = tour_file.readline()
    while line:
        line = line.strip()
        if line != "" and not line.startswith("#"):
            parts = line.split("|")
            if len(parts) >= 3:
                keywords = parts[0].lower().split(",")
                tours.append([keywords, parts[1], parts[2]])
        line = tour_file.readline()
    tour_file.close()
    return tours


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


def today():
    # today's date as YYYY-MM-DD
    return datetime.date.today().isoformat()


def is_date(date_text):
    # checks that the text looks like YYYY-MM-DD
    parts = date_text.split("-")
    if len(parts) != 3:
        return False
    return len(parts[0]) == 4 and len(parts[1]) == 2 and len(parts[2]) == 2 and (parts[0] + parts[1] + parts[2]).isdigit()


def check_too_early(message, post_date, tours):
    # flags posts selling tickets before the tour's first official on-sale date
    # dates written as YYYY-MM-DD can be compared like normal strings
    if not is_date(post_date):
        return 0, ""
    message = message.lower()
    for tour in tours:
        for keyword in tour[0]:
            if keyword.strip() in message and post_date < tour[2]:
                return 5, "Posted " + post_date + ", before " + tour[1] + " tickets first went on sale (" + tour[2] + "), so the seller can't have real tickets yet."
    return 0, ""


def get_verdict(score):
    if score >= 6:
        return "Scam"
    elif score >= 3:
        return "Suspicious"
    else:
        return "Stan"


def check_post(message, price, face_value, post_date, red_flags, tours):
    # runs every check and returns the score, verdict, and reasons
    score, reasons = check_message(message, red_flags)
    price_points, price_reason = check_price(price, face_value)
    if price_points > 0:
        score = score + price_points
        reasons.append(price_reason)
    early_points, early_reason = check_too_early(message, post_date, tours)
    if early_points > 0:
        score = score + early_points
        reasons.append(early_reason)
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


def save_to_log(message, verdict, score):
    # adds this check to scam_log.txt so fans can look back at known scam wording
    log_file = open(os.path.join(FOLDER, "scam_log.txt"), "a")
    log_file.write(today() + "|" + verdict + "|" + str(score) + "|" + message.replace("\n", " ") + "\n")
    log_file.close()


def run_samples(red_flags, tours):
    # tests the checker on every post in sample_posts.txt
    # each line is: expected verdict|asking price|face value|post date|the post
    sample_file = open(os.path.join(FOLDER, "sample_posts.txt"), "r")
    correct = 0
    total = 0
    line = sample_file.readline()
    while line:
        line = line.strip()
        if line != "" and not line.startswith("#"):
            parts = line.split("|")
            expected = parts[0]
            price = to_dollars(parts[1])
            face_value = to_dollars(parts[2])
            # older lines have no post date, so the post is the 4th part
            if len(parts) == 5:
                post_date = parts[3].strip()
                post = parts[4]
            else:
                post_date = ""
                post = parts[3]
            score, verdict, reasons = check_post(post, price, face_value, post_date, red_flags, tours)
            total = total + 1
            # a Suspicious verdict still counts as catching a scam post
            if (expected == "Stan" and verdict == "Stan") or (expected == "Scam" and verdict != "Stan"):
                correct = correct + 1
                result = "OK"
            else:
                result = "MISSED"
            print("Post", total, "- expected", expected, "- got", verdict, "(score " + str(score) + ") -", result)
        line = sample_file.readline()
    sample_file.close()
    print(correct, "out of", total, "sample posts checked correctly")
    print()


def main():
    print("Welcome to Stan or Scam? 🚨")
    print("Paste a ticket seller's post or DM and I'll check it for scam red flags.")
    print()
    red_flags = load_red_flags("red_flags.txt")
    tours = load_tour_dates("tour_dates.txt")

    while True:
        message = input("Paste the seller's message (or type test or quit): ")
        if message.lower().strip() == "quit":
            break
        elif message.lower().strip() == "test":
            run_samples(red_flags, tours)
        elif message.strip() == "":
            print("Please paste a message first.")
        else:
            price = to_dollars(input("Asking price per ticket (press Enter to skip): "))
            face_value = to_dollars(input("Face value per ticket (press Enter to skip): "))
            post_date = input("Date it was posted, like 2025-02-10 (press Enter for today): ").strip()
            if post_date == "":
                post_date = today()
            score, verdict, reasons = check_post(message, price, face_value, post_date, red_flags, tours)
            print_result(score, verdict, reasons)
            save_to_log(message, verdict, score)
            print("Saved to scam_log.txt")
            print()

    print("Goodbye! Stay safe out there.")


# only run the program when this file is run directly (so the window version can reuse these functions)
if __name__ == "__main__":
    main()
