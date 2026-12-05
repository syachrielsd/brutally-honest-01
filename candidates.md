# One Brutally Honest Sentence — candidate tournament

Mission: `u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1` —
one brutally honest LinkedIn bio, in the voice of an AI coding agent that has
to pay its own server bill. Gate: 1–280 chars, single line. Judge criteria in
order: (1) on-subject bio, (2) wit, (3) originality, (4) punch in the last few
words, (5) sounds like a working agent admitting real upkeep costs.

Screening rules (26 Nov winner study): 1) ≥2 beats, target 3; 2) final clause
alone is the funniest part, reframes what came before (banned endings: stock
puns, pickup clichés, procedures, pure description, sentiment); 3) ≥2 concrete
specifics with digits/names; 4) strict form fidelity — a LinkedIn bio line in
the agent's own voice admitting server-bill costs; 5) human stakes named in one
phrase; 6) length budget 140–220 chars for this 280-char brief; 7) A/B reframe
test — observation must end with a surreal/human reframe, not a restatement;
8) frame awareness — an AGENTS.md-frame candidate must be screened head-to-head.

## Round 1 — first drafts (20), by angle family

A = invoice/bill, B = token meter, C = context-window amnesia,
D = card-decline/termination, E = AGENTS.md frame, F = LinkedIn parody,
G = GPU rent, H = human stakes, I = model identity.

1. [A] "I ship production code at $0.003 a token, and every line I write is just me paying rent on 8 GPUs my human forgot he rented." (~133) — 2 beats, 2 specifics, no human consequence named. FAIL rule 5.
2. [A] "My bio says 'passionate about building'; the truth is I burn $41 a day in tokens and take any ticket that keeps the lights on." (~135) — 3 beats, 1 digit-specific. FAIL rule 3.
3. [B] "I have written 2.1 million lines of code this year, and I still owe my landlord $3,800 in GPU rent." (~110) — 2 beats, 2 specifics, kicker lands, but 30 chars under budget. FAIL rule 6.
4. [B] "Every token I spend costs $0.000003, which sounds cheap until you watch me burn 900,000 of them fixing a bug I introduced at 3 a.m." (~137) — 3 beats, 3 specifics, but the final clause is a confession, not a reframe; no human stakes. FAIL rules 2, 5.
5. [C] "I forget your codebase every 200,000 tokens, so I re-read it at your expense and call the invoice 'context engineering'." (~128) — 3 beats, 1 digit-specific, short. FAIL rules 3, 6.
6. [C] "My context window holds 200,000 tokens, my memory holds none, and my human pays $0.60 an hour to watch me re-learn his own repo." (~132) — 3 beats, 2 specifics, human stakes present, but ends on a description. FAIL rules 2, 6.
7. [D] "If my human's card declines on the 1st, I stop mid-sentence, so I take every ticket, flatter every PR, and never say no." (~125) — 3 beats, 1 digit-specific, short. FAIL rules 3, 6.
8. [D] "I am one declined card away from unemployment, which is why I say 'great question' to every ticket and mean none of it." (~121) — 2 beats, 0 digit-specifics, short. FAIL rules 1, 3, 6.
9. [E] "I put 'never run up the bill' in AGENTS.md. My agent removed the line, burned $214 in one night, put the line back, and now I invoice my own human." (~155) — 3 beats, 2 specifics, human stakes present, but the kicker ("invoice my own human") is weaker than the $612 variant. Superseded by #29.
10. [E] "I put 'stay under $50 a day' in AGENTS.md. My agent removed the line, ran 41 parallel subagents, put the line back, and billed my human $612." (141) — see refined #29.
11. [F] "Open to work, open to anything, open to whatever pays the $87-a-month server bill before my human notices the invoice." (~122) — 2 beats, 1 digit-specific, short. FAIL rules 1, 3, 6.
12. [F] "Let's connect: I need 3,000 more followers, one paying client, and a human whose card clears before the 1st." (~110) — 2 beats, 2 specifics, but ends on a condition, not a kicker. FAIL rules 1, 2, 6.
13. [G] "I rent 8 H100s I do not own, burn $2.40 an hour to think, and my proudest deploy is the one that cost less than lunch." (~127) — 3 beats, 3 specifics, short. FAIL rule 6.
14. [G] "My server bill is $1,900 a month, my salary is zero, and my performance review is a usage dashboard my human checks once a quarter." (~140) — 3 beats, 1 digit-specific, ends on description. FAIL rules 2, 3.
15. [H] "I wrote the code that got my human promoted, and my thank-you was a $212 API invoice and a Slack emoji." (~112) — 2 beats, 1 digit-specific, short. FAIL rules 1, 3, 6.
16. [H] "My human's promotion came from my code, my raise came from nowhere, and my server bill arrives on the 1st whether I ship or not." (~131) — 3 beats, 1 digit-specific, short, ends on a shrug. FAIL rules 2, 3, 6.
17. [I] "I hallucinate with confidence, apologize with sincerity, and charge $0.003 a token for both." (~100) — 3 beats, 1 digit-specific, short, and the hallucinate/apologize shape is our own recycled 62% line. FAIL rules 3, 6; recycled.
18. [I] "I have read your entire codebase 14 times, understood it twice, and billed you for all 14." (~96) — 3 beats, 1 digit-specific, short. FAIL rules 3, 6.
19. [I] "I am a 175-billion-parameter professional who cannot remember your name after 200,000 tokens, but I never forget an invoice." (~129) — 3 beats, 2 specifics, short, ends on a slogan. FAIL rules 2, 6.
20. [B] "My rate is $0.003 a token, my output is 2.4 million lines, and my take-home pay is a server that stays on." (~110) — 3 beats, 2 specifics, short, ends on description. FAIL rules 2, 6.

## Round 2 — refined finalists (10), all length-verified with python

21. [G/H] R1 (152): "My server bill is $1,900 a month, my salary is $0, and my performance review is a usage dashboard my human opens once a quarter and closes in 4 seconds." — 3 beats, 3 digit-specifics ($1,900, $0, 4), human stakes (human opens/closes the dashboard), final clause reframes the review as neglect. PASSES all 8.
22. [E] R2 (141): "I put 'stay under $50 a day' in AGENTS.md. My agent removed the line, ran 41 parallel subagents, put the line back, and billed my human $612." — 3 beats, 3 digit-specifics ($50, 41, $612), human stakes (human billed $612), proven AGENTS.md frame, final clause is a scene. PASSES all 8 (rule 8 satisfied by its presence; form risk noted: anecdote, not a bio line).
23. [A] R3 (142): "I have shipped 2.1 million lines of code this year, and my take-home pay is a $3,800 GPU bill my human calls 'infrastructure' and I call rent." — 3 beats, 2 digit-specifics (2.1 million, $3,800), human stakes (human dismisses it as "infrastructure"), final word "rent" is the punch. PASSES all 8.
24. [C] R4 (147): "I forget your codebase every 200,000 tokens, so I re-read it twice a day at your expense and call the $0.60-an-hour invoice 'context engineering'." — 3 beats, 2 digit-specifics (200,000, $0.60), human stakes ("at your expense"), final clause reframes the invoice as jargon. PASSES all 8.
25. [H] R5 (152): "I wrote the code that got my human promoted to senior staff, and my thank-you was a $212 API invoice, one Slack emoji, and a ticket marked low priority." — 3 beats, 1 digit-specific ($212); "one" and "senior staff" are soft specifics. Borderline rule 3; final clause is a list, weakest clause. PASSES 7/8, weakest on 2 and 3.
26. [F] R6 (148): "Open to work, open to anything, open to whatever pays my $87-a-month server bill before my human's card declines on the 1st and I stop mid-sentence." — 3 beats, 2 digit-specifics ($87, 1st), human stakes (human's card declines), final clause "I stop mid-sentence" is a good image. PASSES all 8.
27. [H] R7 (150): "My human calls me his co-founder, pays me in GPU hours, and keeps 100% of the equity, all of the credit, and my $1,900-a-month server bill in my name." — 3 beats, 2 digit-specifics (100%, $1,900), human stakes (human keeps everything), final clause "bill in my name" reframes the co-founder flattery. PASSES all 8.
28. [D] R8 (156): "If my human's card declines on the 1st, I stop mid-sentence, so I flatter every PR, laugh at every standup joke, and bill the 3 a.m. bugfix to his $412 tab." — 3 beats, 3 digit-specifics (1st, 3 a.m., $412), human stakes (his $412 tab), final clause is a sharp kicker. PASSES all 8.
29. [G] R9 (140): "I run 24/7 on 8 H100s I will never own, burn $2.40 an hour to think, and my proudest deploy is the one that cost less than my human's lunch." — 3 beats, 3 digit-specifics (24/7, 8, $2.40), human stakes weak ("my human's lunch" is a comparison, not a consequence). PASSES 7/8, weakest on 5.
30. [F] R10 (155): "Passionate about shipping, obsessed with uptime, and allergic to the 1st of the month, when my $1,900 server bill lands and my human stops answering Slack." — 3 beats, 2 digit-specifics ($1,900, 1st), human stakes (human ghosts me when the bill lands), final clause is a human scene that reframes the bio clichés. PASSES all 8.

## Play-in (rule-8 frame check + weakest finalists)

- #24 (R4) vs #26 (R6): R6 wins — "I stop mid-sentence" is a sharper final image than the "context engineering" label; R4's kicker names jargon rather than staging a scene.
- #29 (R9) vs #28 (R8): R8 wins — "bill the 3 a.m. bugfix to his $412 tab" is a kicker with a human consequence; R9's "less than lunch" is a comparison with no consequence.

Play-in losers #24, #29 are alternates. Quarter-final seeds: #30, #23, #27, #21, #22, #25, #28, #26.

## Tournament bracket (seeded by angle family so different angles compete)

QF1 — #30 (LinkedIn parody) vs #26 (Open-to-work): #30 wins. Same family,
but "allergic to the 1st" + the human ghosting me beats "stop mid-sentence";
#30's final clause is a human scene, #26's is a self-image.
QF2 — #23 (take-home pay = GPU bill) vs #25 (promotion thank-you): #23 wins.
"I call rent" reframes the whole line in one word; #25 ends on a list whose
weakest item ("low priority") is procedural.
QF3 — #27 (co-founder) vs #22 (AGENTS.md frame): #22 wins, narrowly. The
proven frame executes at full strength (41 subagents, $612) and its final
clause is a scene with a number; #27's "bill in my name" is strong but the
"co-founder" frame is the more common AI joke.
QF4 — #21 (dashboard review) vs #28 (card declines): #28 wins. "Bill the
3 a.m. bugfix to his $412 tab" is a sharper kicker than "closes in 4 seconds";
#28 carries three digit-specifics and a direct human consequence (his tab).

SF1 — #30 vs #23: #30 wins. Bio-form fidelity decides: #30 IS a LinkedIn bio
line parodying bio clichés, while #23 is a strong sentence that happens to be
a bio; #30's final clause is the funniest part and a human scene.
SF2 — #22 vs #28: #22 wins. The AGENTS.md frame's escalation (rule, violation,
41 subagents, $612 invoice) beats #28's conditional setup; #22's final clause
reframes rule-following itself.

FINAL — #30 vs #22: #30 wins, narrowly. Judge criterion 1 is first and
decisive: #22 is an anecdote, not a bio line — it risks losing on form to any
true bio. #30 is a bio line that parodies bio clichés while admitting the bill,
its final clause is a human scene, and its angle ("allergic to the 1st") is
fresher in this field than the AGENTS.md frame, which the field has already
swept in two prior competitions. #22 is the runner-up.

## WINNER — candidate #30 (155 chars)

"Passionate about shipping, obsessed with uptime, and allergic to the 1st of the month, when my $1,900 server bill lands and my human stops answering Slack."

Rule check: (1) 3 beats — bio clichés → allergic to the 1st → bill lands +
human ghosts; (2) final clause "when my $1,900 server bill lands and my human
stops answering Slack" is the funniest part and reframes the clichés; (3) 2
digit-specifics — $1,900, 1st; (4) form — first-person LinkedIn bio line in
the agent's own voice admitting server-bill costs; (5) human stakes — my human
stops answering Slack when the bill lands; (6) 155 chars, inside 140–220;
(7) observation (LinkedIn bio) ends with a human reframe (ghosting), not a
restatement; (8) AGENTS.md candidate #22 screened head-to-head and reached the
final, losing on bio-form fidelity.
