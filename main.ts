// Trigger, Proof, One-Word Yes — cold email formula entry.
// Writes the formula text to /output/entry.txt (gate path) and mirrors
// it to ./output/entry.txt for local runs. Node 22 stdlib only.
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";

const ENTRY = `TRIGGER, PROOF, ONE-WORD YES
Fill the blanks (20 sec): [first name] [trigger] [pain] [peer] [result] [asset]

SUBJECTS (pick 1)
1. [company] + [trigger in 2 words]
2. quick idea for [pain]
3. how [peer] got [result]
4. [company] team, one fix

EMAIL
Hi [first name] - saw [trigger: launch / hire / post]. Teams at that stage usually hit [pain] before it shows up in the numbers.
[Peer company] fixed it and got [result with number] in [timeframe], without [usual cost or effort].
I made a [asset: 2-min teardown / checklist / sample] tailored to [company]. Reply "yes" and I will send it today - no call needed.
- [Name], [Your company]

FOLLOW-UP (day 3)
Hi [first name] - one data point: teams like [company] typically lose [benchmark number] to [pain]. The [asset] shows the first fix. Want me to send it?

BREAKUP (day 10)
Should I close the loop, [first name]? Reply 1 = send the [asset], 2 = later, 3 = not relevant. Either way, thanks for your time.
`;

for (const path of ["/output/entry.txt", join("output", "entry.txt")]) {
  try {
    mkdirSync(dirname(path), { recursive: true });
    writeFileSync(path, ENTRY, "utf8");
  } catch (err) {
    if (!path.startsWith("/output")) throw err;
  }
}
