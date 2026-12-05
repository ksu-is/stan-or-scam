# Stan or Scam? 🚨

A ticket scam checker that protects Megan Thee Stallion and Beyoncé fans.

## Project Overview

Stan or Scam? is a Python app that helps fans figure out if a ticket seller is real before they send any money. A fan pastes in a seller's post, comment, or DM, and the app scans it for scam red flags, gives it a risk score, and explains in plain language why it might be a scam and what to do next.

I came up with this idea because every big tour brings ticket scammers with it. In February 2025, Ticketmaster warned Beyoncé fans that scammers were already selling "tickets" to the Cowboy Carter Tour before tickets had even gone on sale ([FOX 5 Atlanta](https://www.fox5atlanta.com/news/beyonce-ticket-scam-fans-cowboy-carter-alert-ticketmaster)). Fans are so excited to see their favorite artist that they miss the warning signs, and money sent through payment apps can be very hard to get back.

## Features

- **Paste and check.** The fan pastes in the seller's message and the asking price.
- **Red flag scanner.** The app searches the message for warning signs like "Cash App or Zelle only," "friends and family payment," "act fast," PDF or screenshot tickets, "selling for a friend," or asking to move the chat to another app.
- **"Too early" tour check.** The app stores official on-sale dates for upcoming tours, starting with Megan Thee Stallion and Beyoncé, and flags anyone selling tickets before they were actually released.
- **Risk score and verdict.** Each red flag adds points, and the app gives a final verdict: **Stan** (low risk), **Suspicious**, or **Scam** (likely scam).
- **Plain-language explanation.** The app shows which phrases raised a red flag and why, then gives next steps, like buying through official resale and reporting scammers at [ReportFraud.ftc.gov](https://reportfraud.ftc.gov/).
- **Scam log.** Checked messages are saved to `scam_log.txt` so fans can look back at known scam wording.
- **App window.** A Tkinter window where fans paste a post and get a color-coded verdict: green for Stan, yellow for Suspicious, red for Scam.

## Example

A fan sees this post on X: *"2 Beyoncé floor seats $80 each!! Cash App only, first come first serve, DM me fast"*. They paste it into Stan or Scam?. The app flags "Cash App only," "first come first serve," and a price far below face value, gives it a **Scam** verdict, and tells the fan to buy through official resale instead.

## Technology

- Python 3 (no extra installs needed)
- String methods, lists, loops, if/elif statements, and functions to scan messages and add up the risk score
- Text files for the red-flag phrases (`red_flags.txt`), official tour on-sale dates (`tour_dates.txt`), sample posts (`sample_posts.txt`), and the scam log (`scam_log.txt`)
- `datetime` for the "too early" check
- Tkinter for the app window
- GitHub for version control

## How to Run

1. Download or clone this repository and keep all of the files in the same folder.
2. **App window:** run `python3 stan_or_scam_gui.py`, paste a seller's post, fill in the price, face value, and date it was posted, then click **Check it**.
3. **Text version:** run `python3 stan_or_scam.py`, paste a post, and answer the questions. Type `test` to run the checker on all 15 sample posts, or `quit` to stop.

## Project Slide

[StanOrScam_ChristianGreene.pptx](StanOrScam_ChristianGreene.pptx) is a one-slide introduction to the project for non-technical readers.

## Current Status

After Sprint 3, Stan or Scam? scans a message for 26 red-flag phrases, checks the price against face value, flags posts made before a tour's official on-sale date (Beyoncé's Cowboy Carter Tour and Megan Thee Stallion's Hot Girl Summer Tour so far), and gives a Stan / Suspicious / Scam verdict with reasons and next steps. It works as a text program and as an app window, saves every check to a scam log, and checks 15 out of 15 sample posts correctly.

## Future Ideas

- Add more tours and artists to `tour_dates.txt`
- Let fans add their own red flags from the app window
- Turn the app into a Flask web page so fans can use it from their phones

**Disclaimer:** Stan or Scam? gives warnings, not guarantees. A low score does not mean a seller is safe, so fans should still buy through official sellers whenever they can.

## Project Developer

Christian Greene
Individual project for Application Development I (IS 3020), Kennesaw State University
