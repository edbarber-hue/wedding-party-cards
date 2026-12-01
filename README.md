# Wedding Party Trump Cards

Top Trumps–style cards for the wedding party. Ricki answers a short interview about each bridesmaid, and her answers become each card's name, description and six stats.

## What's here

| File | What it is |
| --- | --- |
| `index.html` | **Ricki's Interview** – the flashcard interview site. One screen per question, all bridesmaids on each screen. Type or speak written answers, drag a slider for 1–100 ratings. Builds a preview card for every bridesmaid and exports rows for the card-builder spreadsheet. |
| `sample-card/` | The sample card design: front (`Main.dc.html`), back (`Back.dc.html`) and a card file showing every answer and how the stats are worked out (`CardFile.dc.html`). |

### Running the interview outside Claude

`index.html` is a single self-contained page. It was built to run as a Claude artifact, where it also gets voice answers, a read-aloud interviewer, shared saving and CSV download. Opened anywhere else (a browser, GitHub Pages), it still works with typed answers, and answers are saved in that browser only. The bridesmaid list is not stored in this file: add the names on the **The squad** tab.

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

- **Each stat** = the average of its three ratings, rounded. Example: Heart 100, 94, 96 → 96.7 → **97**.
- **Title** = her highest stat: Dance Floor → The Dance Floor Menace · Stamina → The Last One Standing · Hype → The Hype Machine · Loyalty → The Ride-or-Die · Chaos → The Wildcard · Heart → The Big Softie.
- **Banner** = questions 12 + 13, e.g. "47 GROUP CHATS NAMED".
- **Description** = how she knows her, years, what she's known for, superpower, kryptonite.
- **Class** = heist role.
- **Back of the card** is the same for everyone.
