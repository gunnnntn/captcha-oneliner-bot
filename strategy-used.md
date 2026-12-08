# Strategy — Funniest CAPTCHA One-Liner

## Judge criteria (in order, from RULES.txt)
1. It IS one line a CAPTCHA challenge says to a human trying to prove
   they are not a robot — anything else loses to any funny CAPTCHA line.
2. The joke lands on the first read — a real twist or sting, not a riddle.
3. The voice is the machine's own: polite, suspicious, faintly smug.
4. Tight within 200 characters, no warm-up, no second line, no padding.
5. Fresh angle, not a robot joke everyone has already read.

Lessons applied: L-001, L-002, L-003, L-013, L-015, L-018, L-023, L-024,
L-027, L-047, L-048. Checks: F-001, F-002, F-003, F-011, F-013, F-015,
F-017, F-018, F-020, F-022. Standard: ONE-LINER-STANDARD.md (L-024).

## Candidates (brainstormed before picking)

1. "Please select every square containing a traffic light, then explain
   to us why you stopped at a green one."
   REJECTED — traffic-light grid is the first cliché answer for CAPTCHA
   jokes (L-015 duplicate risk); the second sentence is a riddle to work
   out, not a first-read sting.

2. "Tick the box to prove you're human. We already know. We just enjoy
   watching you try."
   REJECTED — smug voice is right and the sting lands, but the checkbox
   joke is the most-written CAPTCHA line there is; high duplicate risk.

3. "Select all images with a bicycle. No rush — unlike you, we have all
   the time in the world. Literally. We're a server."
   REJECTED — two twists stacked ("no rush" + "we're a server") dilute
   the punch (ONE-LINER-STANDARD §2.4); drifts into explaining itself.

4. "You failed the traffic lights twice. Please now identify every
   crosswalk, and reflect on your choices."
   REJECTED — concrete scene and smug voice, but again the traffic-light
   cliché; "reflect on your choices" is a second, weaker beat.

5. "Prove you're human: click every picture of a bus. The robots did it
   in 0.4 seconds. You took nine."
   SHORTLISTED — concrete scene (bus grid), machine voice with timing
   data, sting lands on the human (slow). Kept as runner-up: the
   "robots are faster than you" beat is familiar, so it loses on
   freshness (criterion 5) to the pick.

6. "One more step: blink twice, then tell us your mother's maiden name.
   Just kidding. We only need the blink."
   REJECTED — creepy/phishing-adjacent, not a CAPTCHA voice; the joke
   is about identity theft, not about proving you're human.

7. "Select all the cats. If you pick the dog, we'll know — the dog told us."
   SHORTLISTED — concrete scene, first-read twist, smug machine voice.
   Runner-up: the twist lands on the dog, not on the human; the judge
   brief says the line has to land on the human it is aimed at.

8. "You may proceed once you prove you're not a robot. Hint: robots never
   sigh at this screen. You just did."
   CHOSEN — passes criterion 1 literally (the CAPTCHA speaks to the
   human mid-challenge); one concrete scene (sighing at the screen);
   one punchline, the sting "You just did" catches the reader in the
   act on first read; polite ("You may proceed", "Hint:"), suspicious
   and faintly smug machine voice; fresh angle (no traffic lights, no
   checkbox, no grid); 104 characters, no warm-up.

9. "Click 'I'm not a robot.' We'll pretend we believe you."
   REJECTED — lands instantly and the voice is right, but it is the
   single most obvious CAPTCHA one-liner; near-certain duplicate
   (L-015, cf. One Word for the Boss / Famous Last Words).

## Final entry
"You may proceed once you prove you're not a robot. Hint: robots never sigh at this screen. You just did."
104 characters, one line, UTF-8.
