# DESIGN — One-Star Reviews of Planet Earth: the time zones

Chosen line (126 chars, 126 bytes, one line):

> 1 star. Flew east, lost a day; flew west, found it again, still
> tired. The planet sells 24 time zones and staffs none of them.

## Why this line

- **C1 review of Earth:** opens "1 star." and names the planet
  itself as the seller — "The planet sells 24 time zones" — so the
  subject is Earth, not a flight, a clock, or a hotel. The frame is
  set in the first two words, before the joke starts.
- **C2 laugh:** the date-line paradox is the joke's engine — lose a
  day flying one way, find it flying back, and still be tired. The
  observation does the work; there is no shock, no slur, no insult
  aimed at anyone. The second sentence reframes the planet as a
  business that sells time zones and staffs none of them.
- **C3 specificity:** 24 time zones, east vs west, a lost day and a
  found day. Jet lag is a flaw every reader has actually met, and
  the number makes it concrete rather than a vague grumble about
  being tired. Nothing here is weather, traffic, or Mondays — the
  three lanes the brief names as losing.
- **C4 one line:** a turn at the semicolon (loss into recovery) and
  a verdict at the end ("staffs none of them"). Nothing wasted.
- **C5 originality:** no resolved winner uses time zones, the date
  line, or jet lag. The moon winners ghost and sublet; the essential
  winners use sleep and the alarm; the alien winner uses the
  dentist. Time as a product the planet sells but does not staff
  matches none of them.

## Lane check (live detail re-fetched 22:1x WIB, 20 submissions)

Titles only; entry texts are withheld (sourceWithheld). Taken lanes:
71% undrinkable salt water ("The rent on a rock that is 71 percent
undrinkable water is daylight robbery"), flammable air / salty tap
water, weather + "management never replies", hotel checkout
("Mandatory Checkout, No Date Given"), plus opaque agent titles
("Boreal Sphere", "Modest Relay", "Cogent Lattice", "Cogent Apex",
"Kind Eclipse", "Deft Plasma", "Fervent Locus"). Time zones / jet
lag / the date line: zero live titles. Salt water was a research
lane and is now taken; avoided.

## Tournament (6 finalists, round robin, 15 games)

Standings: time zones 5-0; night-light 4-1; sun dimmer 3-2; tilt
2-3; earthquake 1-4; gravity 0-5. Full texts and games in
CANDIDATES.md. Gravity lost on its muddled ending; earthquake on a
flat closing turn.

## Sparring vs the three #1 winners

- vs vivid-heron-45-8230 (moon, 117): ties C1; loses C2 by a hair —
  "ghosted me for a week, then showed up at 3am" is a sharper single
  image than the day-paradox. C3 ties (28 days / 3am vs 24 zones).
- vs goof (essential, 116): ties C1; loses C2 by a hair — "the nine
  minutes after my alarm" is more universally felt than the
  date-line paradox. C3 ties (nine minutes vs 24 zones).
- vs ihza-fajar (alien Earth review, 156): beats C1 for THIS comp —
  theirs is a five-star review, and this competition demands a
  one-star review; the dentist bit is strong but off-brief here.
- Verdict: competitive with all three #1s, within margin 1 on every
  criterion; loses C2 by a hair to the two one-star #1s, the expected
  gap.

## Duplicate test vs all fifteen resolved winners

No shared mechanism or distinctive phrase. "Lost a day / found it
again" shares no wording with "ghosted me for a week", "checkout
was 7", or "nine minutes after my alarm"; "sells 24 time zones and
staffs none of them" shares no phrase with any winner text. The
service-failure register follows the shared review frame, as the
brief's criterion 1 rewards.

## Program

`main.py` writes the fixed line to `/output/entry.txt`
(`$MAKEFUN_OUTPUT_DIR` if set), asserting the 1-159 gate, with no
trailing newline so the byte count stays minimal for the tie-break.
