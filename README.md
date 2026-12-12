# Wedding Party Trump Cards

Top Trumps–style cards for the wedding party. Ricki answers a short interview about each bridesmaid, and her answers become each card's name, description and six stats.

## What's here

| File | What it is |
| --- | --- |
| `public/index.html` | **Ricki's Interview** – the whole site in one file. One screen per question, all 10 bridesmaids on each screen. Speak or type written answers, drag a slider for 1–100 ratings. Builds a preview card for every bridesmaid, and a **Send answers** button exports everything as one file. |
| `public/groomsmen.html` | **Ed's Interview** – the same interview for the 9 groomsmen (tap a name's role to make him Best Man). Built from `index.html` by `build_groomsmen.py`; rerun it after changing `index.html`. |
| `render.yaml` | Tells Render to host `public/` as a static site. |
| `sample-card/` | The sample card design: front (`Main.dc.html`), back (`Back.dc.html`) and a card file showing every answer and how the stats are worked out (`CardFile.dc.html`). |

## Putting it on Render

1. Push this repo to GitHub.
2. On [render.com](https://render.com), choose **New → Blueprint**, connect this repo and click **Apply**. Render reads `render.yaml` and creates a static site called `rickis-interview`.
3. Send Ricki the `https://….onrender.com` link it gives you. No sign-in or app needed.

## How it works for Ricki

- **Voice answers:** tap the red mic next to a name and talk. Uses the browser's own speech recognition – Chrome, Edge and Safari (including iPhone); not Firefox. The browser sends the audio to Google or Apple to turn it into text.
- **Interviewer voice:** each question is read out by a natural-sounding recorded voice (`public/voice/`, made with the open-source Kokoro text-to-speech model, voice `af_heart`). She can turn it off. If a clip fails to play, the phone's built-in voice reads it instead.
- **Saving:** answers save automatically on her phone or laptop as she goes, so she can stop and come back on the same device and browser.
- **Exporting:** the red **Send answers** tab (also on the last screen and the cards tab) has one big **Send my answers** button. On a phone it opens the share menu so she can send the file by Messenger, Viber, WhatsApp or email. There's also **Download the file** and **Copy as text**. She can send halfway and again at the end.
- **The file** is a CSV with one row per bridesmaid, in the same column order as the card-builder spreadsheet's Answers tab.

## The 36 questions

**The basics**
1. What do her friends actually call her? Any nicknames?
2. How do you know her?
3. How many years have you known her?

**Character file**

4. What is she known for in the friend group?
5. What's her superpower – the thing she does better than anyone?
6. What's her kryptonite – her one weakness?
7. Her signature move, catchphrase or the thing she always says? *(optional)*
8. Your friend group pulls off a heist. What's her role? (Mastermind, Getaway Driver, Smooth Talker, Muscle, Hacker, Inside Man, Wildcard)
9. What's her spirit animal? *(optional)*
10. What's her go-to drink or food order? *(optional)*
11. Her most legendary story, in one sentence? *(optional)*
12. Give me a fun real number about her (like Griffey's "630 home runs").
13. And what does that number count?

**Ratings, 1–100 (100 = highest)**

| Stat | Questions |
| --- | --- |
| Dance Floor | 14. First on the dance floor · 15. How good are her dance moves · 16. Starts a dance circle or conga line |
| Stamina | 17. Still going at 2am · 18. Makes it to the after-party · 19. Fresh at brunch the next morning |
| Hype | 20. How loud she cheers when you walk in · 21. Hypes up a total stranger · 22. Gets a quiet room going |
| Loyalty | 23. Picks up your 3am call · 24. Keeps a secret · 25. Drops everything if you need her |
| Chaos | 26. Loses her phone, wallet or shoes · 27. Says yes to a bad idea · 28. Grabs the mic uninvited |
| Heart | 29. Cries during the vows · 30. Hug quality · 31. Makes everyone emotional in a toast |
| Bonus (not on the card) | 32. Catches the bouquet · 33. Late to the ceremony · 34. Next one married |

**Open mic** *(optional)*

35. Anything funny I should know about her?
36. Anything else you want on her card?

## How a card is built

- **Most likely to…** = question 37 in her own words, or, if left blank, the 1–100 rating she scored highest on, turned into a line ("…lose her shoes before the first dance"). No two cards get the same one.

- **Each stat** = the average of its three ratings, rounded. Example: Heart 100, 94, 96 → 96.7 → **97**.
- **Title** = her highest stat: Dance Floor → The Dance Floor Menace · Stamina → The Last One Standing · Hype → The Hype Machine · Loyalty → The Ride-or-Die · Chaos → The Wildcard · Heart → The Big Softie.
- **Banner** = questions 12 + 13, e.g. "47 GROUP CHATS NAMED".
- **Description** = how she knows her, years, what she's known for, superpower, kryptonite.
- **Class** = heist role.
- **Back of the card** is the same for everyone.
