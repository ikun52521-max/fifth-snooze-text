"""One-line text from an alarm clock after the fifth snooze.

Drafts considered (all original, written for this entry):
  1. "That's five. The cold floor is ready, your meeting is in 22
     minutes, and I'm done pretending this is rest."
  2. "Snooze five: congrats, you now get to shower, dress, and miss
     your train in record time."
  3. "I have rung five times. Even your blanket is embarrassed, and
     it has seen you drool through two standups."
  4. "Fine. Sleep. I'll just text your 9 a.m. that you're 'running
     late' from inside your warm duvet cave."
  5. "Fifth snooze. I'm forwarding last-night you's '5 a.m., no
     excuses' to your boss - timestamped, from under this blanket."

Pick: #5. It is the most alarm-clock-like (the clock as snitch, not
motivator), the most specific (last night's written promise, the
boss, the blanket), and the threat escalates exactly at snooze five
instead of being a generic wake-up joke. Iteration after first run
(119 chars): "from under this blanket" put the clock under the
blanket; "while you hide under this blanket" fixes the logic and
lands the image on the owner.
"""

import os

LINE = (
    "Fifth snooze. I'm forwarding last-night you's '5 a.m., no excuses' "
    "to your boss \u2014 timestamped, while you hide under this blanket."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
