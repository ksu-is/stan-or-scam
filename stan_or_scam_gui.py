# Stan or Scam? - window version (Tkinter)
# Christian Greene
# IS 3020 Application Development I, Kennesaw State University

import tkinter as tk
import stan_or_scam as checker

# colors for the window and each verdict
BACKGROUND = "#1B0F24"
CARD = "#2A1A36"
PINK = "#FF2E88"
GOLD = "#F5C518"
VERDICT_COLORS = {"Stan": "#1E8E3E", "Suspicious": "#E8A317", "Scam": "#C62828"}

red_flags = checker.load_red_flags("red_flags.txt")
tours = checker.load_tour_dates("tour_dates.txt")


def check_clicked():
    # runs the same checks as the text version and shows the result in the window
    message = message_box.get("1.0", "end").strip()
    if message == "":
        verdict_label.config(text="Paste a message first", bg="#555555")
        return
    price = checker.to_dollars(price_entry.get())
    face_value = checker.to_dollars(face_entry.get())
    post_date = date_entry.get().strip()
    score, verdict, reasons = checker.check_post(message, price, face_value, post_date, red_flags, tours)

    verdict_label.config(text=verdict.upper() + "   risk score " + str(score), bg=VERDICT_COLORS[verdict])
    reasons_box.config(state="normal")
    reasons_box.delete("1.0", "end")
    if len(reasons) == 0:
        reasons_box.insert("end", "No red flags found. Still buy through official sellers when you can!")
    else:
        for reason in reasons:
            reasons_box.insert("end", "• " + reason + "\n")
    if verdict != "Stan":
        reasons_box.insert("end", "\nNext steps: don't send money yet. Buy through official resale like Ticketmaster, pay with a credit card, and report scams at reportfraud.ftc.gov")
    reasons_box.config(state="disabled")
    checker.save_to_log(message, verdict, score)


def clear_clicked():
    # empties every box so the fan can check a new post
    message_box.delete("1.0", "end")
    price_entry.delete(0, "end")
    face_entry.delete(0, "end")
    date_entry.delete(0, "end")
    date_entry.insert(0, checker.today())
    verdict_label.config(text="Paste a post to get a verdict", bg=CARD)
    reasons_box.config(state="normal")
    reasons_box.delete("1.0", "end")
    reasons_box.config(state="disabled")


def make_entry(parent, label_text, column):
    # one small labeled box for the price, face value, or date
    tk.Label(parent, text=label_text, fg="white", bg=BACKGROUND, font=("Arial", 12)).grid(row=0, column=column, sticky="w", padx=(0, 12))
    entry = tk.Entry(parent, width=14, font=("Arial", 13))
    entry.grid(row=1, column=column, sticky="w", padx=(0, 12))
    return entry


def build_window():
    # creates the window and all of its boxes and buttons
    global message_box, price_entry, face_entry, date_entry, verdict_label, reasons_box
    window = tk.Tk()
    window.title("Stan or Scam?")
    window.configure(bg=BACKGROUND, padx=24, pady=20)

    tk.Label(window, text="Stan or Scam? 🚨", fg=PINK, bg=BACKGROUND, font=("Arial", 30, "bold")).pack(anchor="w")
    tk.Label(window, text="Paste the post. Get the verdict. Keep your money.", fg=GOLD, bg=BACKGROUND, font=("Arial", 14, "italic")).pack(anchor="w", pady=(0, 14))

    tk.Label(window, text="Seller's post or DM", fg="white", bg=BACKGROUND, font=("Arial", 12)).pack(anchor="w")
    message_box = tk.Text(window, height=5, width=60, wrap="word", font=("Arial", 13))
    message_box.pack(anchor="w", pady=(2, 12))

    boxes = tk.Frame(window, bg=BACKGROUND)
    boxes.pack(anchor="w", pady=(0, 14))
    price_entry = make_entry(boxes, "Asking price", 0)
    face_entry = make_entry(boxes, "Face value", 1)
    date_entry = make_entry(boxes, "Date posted", 2)
    date_entry.insert(0, checker.today())

    buttons = tk.Frame(window, bg=BACKGROUND)
    buttons.pack(anchor="w", pady=(0, 14))
    tk.Button(buttons, text="Check it", command=check_clicked, font=("Arial", 14, "bold"), padx=16).pack(side="left", padx=(0, 10))
    tk.Button(buttons, text="Clear", command=clear_clicked, font=("Arial", 14), padx=10).pack(side="left")

    verdict_label = tk.Label(window, text="Paste a post to get a verdict", fg="white", bg=CARD, font=("Arial", 20, "bold"), padx=14, pady=10, anchor="w")
    verdict_label.pack(fill="x", pady=(0, 10))
    reasons_box = tk.Text(window, height=7, width=60, wrap="word", font=("Arial", 12), bg=CARD, fg="white", relief="flat", padx=10, pady=8)
    reasons_box.pack(anchor="w")
    reasons_box.config(state="disabled")
    return window


# only open the window when this file is run directly
if __name__ == "__main__":
    window = build_window()
    window.mainloop()
