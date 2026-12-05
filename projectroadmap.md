# Stan or Scam? Project Roadmap

Developer: Christian Greene (solo project)

## Sprint 1
- [x] Choose a project topic and turn in Exercise 6
- [x] Add the project to the Teams Projects spreadsheet
- [x] Join the ksu-is GitHub organization
- [x] Create the stan-or-scam repository with an open source license
- [x] Write README.md with the project overview, features, and goals
- [x] Find a related Python repository, read the code, and try running it (see Codebase Review below)

## Sprint 2 (Christian Greene)
- [x] Create `red_flags.txt` with scam phrases and a point value for each one
- [x] Write a `check_message()` function that searches a pasted message for each red flag (using `.lower()` and `in`) and adds up a risk score
- [x] Print a Stan / Suspicious / Scam verdict along with the list of red flags that were found
- [x] Add a price check that flags prices far below face value
- [x] Write 10 sample seller posts (5 that sound legit, 5 scams) and test the checker on all of them

### Sprint 2 Progress Notes
- `stan_or_scam.py` was built in small steps, with one commit for each feature: scanning for red flags, the verdict and loop, the price check, and the sample post test mode.
- `red_flags.txt` holds 21 scam phrases. Each line is `phrase|points|reason`, so I can add new scam phrases without changing the code.
- The score turns into a verdict: **Stan** (0-2 points), **Suspicious** (3-5), or **Scam** (6+). A price under half of face value adds 3 points.
- Typing `test` in the program runs every post in `sample_posts.txt`. Result: **10 out of 10 sample posts checked correctly**. All 5 legit posts got Stan. 4 scam posts got Scam and 1 got Suspicious (score 5), which still counts as caught.
- Something I learned: one scam post only asked for a deposit and to move to WhatsApp, so it scored lower than the others. The "too early" tour date check in Sprint 3 should help catch posts like that.

## Sprint 3 (Christian Greene)
- [x] Create `tour_dates.txt` with official on-sale dates for Megan Thee Stallion and Beyoncé tours and add the "too early" check
- [x] Build the interface (Tkinter window) that shows the verdict and red flags
- [x] Add next-step tips and the ReportFraud.ftc.gov link to every result (finished early, during Sprint 2)
- [x] Save each checked message and its verdict to a scam log file
- [x] Update README.md with instructions for running the app
- [x] Add more real scam wording to `red_flags.txt` and more sample posts to test with
- [x] Create a one-slide PowerPoint introducing the project (`StanOrScam_ChristianGreene.pptx`)

### Sprint 3 Progress Notes
- Moved the program flow into `main()` with an `if __name__ == "__main__"` check, so the window version can import and reuse the same checker functions.
- `scam_log.txt` saves the date, verdict, score, and message for every post that gets checked.
- `tour_dates.txt` holds real on-sale dates: Beyoncé's Cowboy Carter Tour (BeyHive presale Feb 11, 2025) and Megan Thee Stallion's Hot Girl Summer Tour (Citi presale Mar 20, 2024). A post that mentions the tour and was made before that date gets 5 points, because the seller couldn't have had real tickets yet.
- Added 5 more red flags (26 total) and 5 more sample posts, including two too-early scams. Test result: **15 out of 15 sample posts checked correctly**.
- `stan_or_scam_gui.py` is a Tkinter window with a color-coded verdict: green for Stan, yellow for Suspicious, red for Scam.

## Future Ideas
- [ ] Add more tours and artists to `tour_dates.txt`
- [ ] Let fans add their own red flags from the app window
- [ ] Turn the app into a Flask web page so fans can use it from their phones

## Sprint 1 Codebase Review

**Reference project**
[Ticket Resale Account Risk Screening Tool](https://github.com/Melinda111-F/ticket-resale-risk-screening) by Melinda111-F

**What it does**
A beginner-friendly Python project that screens accounts on a fictional ticket resale marketplace. It reads account activity and follower data from CSV files, flags accounts that behave unusually, and exports the results as CSV files for a Power BI report. It only uses the Python standard library, and all 12 accounts in its data are made up.

**What I reviewed**
- `create_accounts_dictionary()` in `ticket_account_risk.py` reads `data/accounts.csv` one line at a time with `.readline()`, `.strip()`, and `.split(",")`, which is the same file reading we practiced in the Python Fundamentals file module.
- `add_risk_candidate_groups()` is where the rules live. Each rule is one `if` statement, like "sends a lot of messages but has very few listings" or "brand-new account sending a lot of messages." When a rule matches, the rule's name is appended to that account's `risk_groups` list, so the program can explain *why* an account was flagged instead of just saying it is risky.
- `get_quantile()` decides what counts as "high" or "low" by comparing each account to the rest of the dataset (for example, the top 20% of message counts).
- The thresholds, like `P_HIGH_MESSAGES = 0.80` and `NEW_ACCOUNT_DATE`, are kept in a separate `constants.py` file, so the rules can be adjusted without rewriting the main code.
- The README is careful to say the results are "screening indicators," not proof of fraud.

**What happened when I tried to run it**
I ran it with Python 3.14 using `python3 ticket_account_risk.py`, and it worked on the first try with no installs because it only uses the Python standard library. It flagged 4 risk candidates in the made-up data: `newdeal_88` matched all 4 rules, `vip_fastpass` matched 2, and `quicktransfer` and `concert_friend` matched 1 each. It also flagged 4 sellers whose followers are mostly risky accounts (`vip_fastpass`, `maple_seats`, `seat_helper`, and `quicktransfer`) and wrote two CSV files to the `output` folder for Power BI. I also ran its tests with `python3 -m unittest discover -s tests`, and all 7 tests passed. Seeing the output showed me why listing the matched rules matters: I could tell right away *why* each account was flagged, which is what I want Stan or Scam? to do for fans.

**What I plan to use**
- The "one rule = one `if` statement, append the matched rule to a list" design. Stan or Scam? will do the same thing with red-flag phrases, so every verdict comes with a list of reasons.
- Keeping the rules separate from the logic. Their thresholds live in `constants.py`, and my red-flag phrases and point values will live in `red_flags.txt`, so I can add new scam phrases without changing my code.
- The "warning, not proof" approach in their README, which I also included in mine.

**How my project is different**
This project looks at account behavior across a whole marketplace dataset. Stan or Scam? checks the actual text of one post or DM that a fan is about to answer, and it adds a check for tickets being sold before a tour's official on-sale date.

I also forked the reference project into our class organization: [ksu-is/ticket-resale-risk-screening](https://github.com/ksu-is/ticket-resale-risk-screening)
