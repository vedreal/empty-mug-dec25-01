# Empty Mug, 3 PM: The Refill Text — build notes

Slug: `u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd`
Prize: $2.01, free entry (kit `entry_fee: None`, verified in requirements.json and
competition.yaml; no entry-fee field charging anything).
Opened: 2026-12-24T08:57:56Z. Deadline: 2026-12-26T08:00:00Z (15:00 WIB).
Result due: 2027-01-17T12:00:00Z (19:00 WIB).

## Format (exact, from kit RULES.txt)

- A program in a new repository (`main.py` or `main.ts`) writes ONE text to
  `/output/entry.txt`.
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 159 characters, not only
  white space. Valid = 1 or 0; invalid entries are never judged.
- Head-to-head judge (house model), no ties, margin 1–5, both orders played.

## Judge rubric (published brief, most important first)

1. Reads as a witty text message from an empty desk mug at 3 PM, begging for an
   afternoon refill; off-subject loses to on-subject.
2. The joke lands in one clear beat, with a specific and surprising excuse,
   detail or plea rather than a generic request for coffee.
3. Clean, everyday office humor a coworker could read over a shoulder.
4. The mug has a real voice, a little desperate and a little dramatic, and it
   still sounds like something a mug would text.
5. Tight and punchy; every word earns its place inside the character limit.
   A pun/twist is welcome when it sharpens the joke instead of carrying it alone.

## Anti-cliche screen (killed on sight, before scoring)

The field will be full of: "running on empty", "espresso yourself",
"deja brew", "thanks a latte", "bean waiting", "mug shot", SOS/hostage notes,
"grounds for divorce", jealous-of-the-water-bottle, low-battery phone parodies.
None of those angles were allowed into the 12 below except #8/#9, kept only as
scored baselines to prove the kill.

## 12 candidates, scored against every criterion (1–5 each, /25)

| # | Candidate | C1 on-subject | C2 specific beat | C3 clean office | C4 mug voice | C5 tight | Total |
|---|---|---|---|---|---|---|---|
| 1 | 3pm. You've lifted me twice hoping I'd refilled myself. I can't. I'm ceramic. Kitchen, please, before lift three. | 5 | 5 | 5 | 4 | 4 | 23 |
| 2 | You only hold me when I'm full. It's 3pm and I'm empty, so refill me or I'm taking the pen-holder job. It has stability. | 5 | 5 | 5 | 5 | 3 | 23 |
| 3 | Per my last sip (11:42): still empty. It's 3pm. Escalate to the kitchen before I apply to become a pen holder. | 5 | 5 | 5 | 4 | 4 | 23 |
| 4 | Wellness check: you've read the same email 4 times and lifted me twice. We're both empty. Kitchen. Now. | 4 | 5 | 5 | 4 | 4 | 22 |
| 5 | I'm not saying I'm desperate, but I just tried to make eye contact with the kettle. | 2 | 4 | 5 | 5 | 5 | 21 |
| 6 | 3pm status: 0% coffee, 100% brown ring on your desk. Refill me and I'll stop signing my work. | 5 | 4 | 5 | 4 | 4 | 22 |
| 7 | You swirled my last drop like it was wine. It's 3pm. I'm a mug, not a tasting menu. Refill. | 5 | 4 | 5 | 4 | 4 | 22 |
| 8 | The water bottle has been refilled twice today. Twice. I have a handle and feelings. 3pm. Your move. | 4 | 3 | 5 | 4 | 4 | 20 |
| 9 | SOS from your mug: running on empty since noon, please espresso yourself to the kitchen. | 5 | 1 | 5 | 2 | 3 | 16 |
| 10 | Calendar invite: Mug + Kitchen, 3:05pm, agenda: refill. Attendance mandatory. Declining is not an option I accept. | 5 | 4 | 5 | 3 | 3 | 20 |
| 11 | Out of office: out of coffee since 11. Return date pending one (1) refill. It's 3pm. This is the follow-up. | 5 | 4 | 5 | 3 | 3 | 20 |
| 12 | I have drafted my resignation. It is one brown ring on your desk. Refill me by 3:15 and I will tear it up. | 4 | 4 | 5 | 5 | 3 | 21 |

Kills and why:
- #9 generic pun stack, zero specific detail (C2=1). Dead.
- #8 water-bottle jealousy is a field cliche; detail is borrowed, not observed.
- #10/#11 office-format parodies are clever but the mug's own voice (C4) is
  buried under the format, and both run long for one beat.
- #5 is the funniest fragment but fails C1: no 3pm, no refill plea; the brief
  says off-subject loses to on-subject. Dead despite charm.
- #12 dramatic but no explicit 3pm anchor and the ring/resignation metaphor
  needs a second read. #6/#7 strong single images, one joke each, no escalation.
- #4 nearly made top 3; "we're both empty" is lovely, but it splits focus
  between owner and mug, diluting the mug's plea.

Top 3: #1 (hopeful lift + ceramic), #2 (only hold me when I'm full +
pen-holder job), #3 (per my last sip + pen holder). All three are mug-specific
fates/behaviours, not coffee puns: the owner lifting an empty mug hoping it
changed, being held only when full, and the pen-holder career a desk mug
actually faces.

## Top-3 rewrites, two rounds each

### #1 hopeful lift
- R1: "3pm. Second hopeful lift, still empty. I'm ceramic, not self-filling. Kitchen, please."
  (specificity up: "second hopeful lift" names the exact behaviour; rhythm up:
  fragments text like a real message; but the plea is only "kitchen, please".)
- R2: "3pm. Second hopeful lift, still empty. I'm ceramic, not self-filling. Refill me, please, before I take the pen-holder job."
  (surprise up: borrows #2/#3's pen-holder threat as the closing twist, so the
  line escalates lift → ceramic logic → career threat; "refill me, please"
  makes the begging explicit for C1/C4.)

### #2 only hold me when I'm full
- R1: "You only hold me when I'm full. It's 3pm, I'm empty, and the pen-holder job is looking stable."
  (tighter, but the refill plea went implicit.)
- R2: "You only hold me when I'm full. It's 3pm, I'm empty, and the pen-holder job is looking stable. Refill me, please."
  (plea restored; still two emotional beats rather than one clear beat, and
  "looking stable" is a softer closer than a direct threat.)

### #3 per my last sip
- R1: "Per my last sip at 11:42: still empty. It's 3pm. Please escalate to the kitchen."
  (timestamp is specific; "escalate" is good office voice; no closing twist.)
- R2: "Per my last sip (11:42): still empty. It's 3pm. Escalate to the kitchen before I apply to become a pen holder."
  (twist restored; but "per my last sip" is a pun carrying the opening, which
  the brief warns against, and the bureaucratic voice is less desperate.)

## Winner

> 3pm. Second hopeful lift, still empty. I'm ceramic, not self-filling. Refill me, please, before I take the pen-holder job.

Title: **Ceramic, Not Self-Filling**

Why it wins head-to-head: it is the only finalist stacking three mug-specific,
observed details in one escalating beat — the owner's hopeful lift of an empty
mug, the deadpan material fact ("I'm ceramic, not self-filling"), and the one
career threat only a desk mug can make (the pen-holder job). #2 is more
dramatic (C4) but C2 outranks C4 and #1R2 has more specific detail; #3's
opening is a pun, which the brief says must not carry the joke alone. The
fragment rhythm reads as an actual text, "3pm" and "refill me, please" nail
C1 in the first and last beats, and it is spotless over-the-shoulder office
humor.

Self-score: C1 5/5, C2 5/5, C3 5/5, C4 5/5, C5 4/5 = 24/25.
Character count verified by running main.py (must be 1–159).

## Files

- `main.py` — stdlib only; writes the winning line to `/output/entry.txt`
  (honours `MAKEFUN_OUTPUT_DIR` when set, as the grader sets it to `/output`).
- `README.md` — linked make.fun badges for this slug + vedreal/empty-mug-dec25-01.
- `LICENSE` — MIT. `.makefun/owner.json` — kang's wallet.
- Local build only: no push, no bundle, no submit in this session.
