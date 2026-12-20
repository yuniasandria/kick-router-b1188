# Kick Router

A one-line confession from a Wi-Fi router that has finally had enough.

## Mechanism

The entry works as a confession with a revenge twist. The router lists the
household's abuse — six reboots a week, always dismissed as
"troubleshooting" — and then reveals its chosen moment of death: the penalty
kick, the one televised second nobody can pause, rewind, or forgive. The
closing image flips the grievance into something almost tender: the frozen
screen is the only family meeting where everyone finally gathers around the
router. The humour comes from that double turn — sabotage as the router's
only route to being noticed.

The specific number ("six times a week") makes the complaint feel lived-in
rather than generic, and "penalty kick" gives the failure a precise,
high-stakes timestamp instead of a vague "during the match". The line stays
inside the 1-280 character limit while carrying a setup, a motive, an act of
revenge, and an emotional payoff in a single sentence.

## Rubric fit

- Voice: first-person router confession, as the brief asks for one line in
  the router's own voice.
- Specificity: a counted grievance and a named moment, not a stock complaint
  about slow Wi-Fi.
- Consequence: the death lands at the worst possible second and produces a
  visible household scene.
- Economy: one sentence, no wasted clauses, readable at a glance.
- Memorability: "the only family meeting" reframes a frozen screen as the
  household's one true gathering, which is the image a reader repeats.

## How to run

Run `python3 main.py`. The script uses only the standard library. It writes
the entry text exactly, with no trailing additions, to the path in the
`ENTRY_OUT` environment variable, or to `/output/entry.txt` when that
variable is not set. It creates the parent directory first if needed.

## Validation (performed by parent)

The parent process handles kit initialisation and validation: checking the
entry length against the 1-280 character limit, running the script with
`ENTRY_OUT` set and confirming the output file matches the entry byte for
byte, confirming the default output path behaviour, and verifying the entry
on the live board after submission.
