#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story -- make.fun entry.

Writes the entry to /output/entry.txt (174 characters + newline).

The entry:
    At 2 AM the pager woke you: the database was gone, the backups were
    empty files, and the last deploy note read 'cleanup - deleted the old
    backups, they were taking up space.'

Why this one won the sparring (judge brief's criteria, in order):
1. One sentence, one horror story: a single sentence, one terminal
   period, no abbreviations or inner periods.
2. Names real dev nightmares, two of them at once: a production database
   lost, and backups that turn out to be empty files -- the untested
   backup, the nightmare every dev has heard about and fears.
3. Lands the scare with a payoff, not just a bad situation: the last
   clause reveals the backups were deleted on purpose, by a teammate,
   to save space. The dread is that the disaster was self-inflicted
   and irreversible.
4. Scarier than the alternatives: total, unrecoverable data loss at
   2 AM, with the cause staring back at you from the deploy log.
5. Memorable: the quoted deploy note is the line that sticks -- a
   small, plausible, darkly funny sentence that explains everything.

Candidates it beat in sparring: the Friday 11:58 PM deploy whose
rollback button was removed in the same deploy; the AWS keys pushed
to a public repo and the $48,000 miner bill by Monday; the intern's
rm -rf on the production server with the backup job scheduled for
tomorrow; the prod-only bug whose only rollback expert left the
company yesterday. Each names a real nightmare, but none lands its
scare as hard as the quoted cleanup note.
"""

import os

ENTRY = (
    "At 2 AM the pager woke you: the database was gone, the backups were "
    "empty files, and the last deploy note read 'cleanup - deleted the old "
    "backups, they were taking up space.'"
)


def write_entry() -> str:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    write_entry()
