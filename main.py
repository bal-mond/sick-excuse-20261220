#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Draft candidates (judged on specificity, surprise, lands on first read):
1. "I can't come in - my pants called in sick first, so I'm staying home out of solidarity; we're a team."
   Specific image, clean twist, very readable. Strong contender.
2. "I trusted gas-station sushi at 2 a.m. like it was a personality trait, and now my stomach is holding a press conference."
   Vivid and specific, surprise ending; slightly longer setup.
3. "My cat sat on my laptop, sent 'per my last email' to my boss, and now I legally cannot show my face."
   Relatable remote-work twist, lands fast.
4. "I can't come in - my back went out bending down to pick up the motivation I dropped on Friday."
   Sharp metaphor, but more wry than laugh-out-loud.
5. "My toddler licked a shopping cart, kissed me, and now we're both in a committed relationship with the bathroom floor."
   Highly specific and relatable for parents, gross-funny twist.
6. "I woke up fluent in a language nobody at work speaks, and I'm too polite to mime the quarterly report."
   Absurd surprise, a little less grounded/relatable.
7. "My alarm clock unionized overnight and is demanding weekends, so we're currently in negotiations."
   Cute personification, but the excuse itself is indirect.
8. "I pulled a muscle trying to look busy yesterday, and my doctor has prescribed actually resting."
   Relatable office satire, lands cleanly, milder surprise.
9. "I'm not sick, I'm having a severe allergic reaction to meetings that could have been emails."
   Very relatable, but a familiar office-joke template.
10. "My immune system read the group chat, saw Dave is bringing his mystery cough again, and quit on the spot."
    Specific character detail (Dave), strong twist, relatable office dread.

Final pick: candidate 5, tightened. It wins on all three criteria: the
shopping-cart detail is hyper-specific (not a generic "I'm sick" template),
the kiss creates a clear cause-and-effect chain anyone with a toddler
recognizes instantly, and "dating the bathroom floor" is a sharp,
unexpected final twist that lands on first read. Candidates 1 and 10 were
runners-up; 9 was cut as too familiar a template.
"""
import os

LINE = "I can't come in — my toddler licked a shopping cart, kissed me on the mouth, and now we're both dating the bathroom floor."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
