# Contributing

This studio documents craft and place-led architecture for people and for agents. Additions should make a skill easier to run, or make a drawing, audit, or monograph easier to produce. The existing essays, rubrics, trap lists, and research notes stay intact.

## Before you edit

Read `AGENTS.md` and the skill page you are touching. The README "Start here" section and `docs/verified-commands.md` show commands that were run, with the output they printed.

The README states MIT License, and the badge links to a `LICENSE` file. That file is not in the tree. Do not add a `LICENSE` file, and do not edit the README license lines.

Do not deploy the studio site, and do not edit hosting configuration under `web/` (including `firebase.json` and `.firebaserc`).

## What to add

- A new section, a new guide, or a new example file.
- A command you have run from the repository root, with the exit code and a short excerpt of the output.
- A note marked **NOT AVAILABLE** when a command could not be run in the environment you have.

## What to leave in place

- Do not delete or shorten an existing section, skill, research document, or file.
- Do not remove, correct, or reword an existing claim about a count, a capability, or a standard. If the code disagrees with the claim, write that disagreement in the pull request description and leave the claim as it stands.
- Do not invent scores, sample plates, testimonials, or metrics. A number in the docs has to come from a command you ran, and the surrounding text has to say which command.
- Do not add pricing, enrollment, course offers, or other marketing.

Documentation work should leave tests, CI, `mcp-server/`, and skill manifests untouched. Those areas are in active development separately.

## Checking a change

From the repository root, with Python 3:

```bash
python3 -m unittest tests.test_skills_and_mcp
```

On 2026-12-15 that command printed `Ran 61 tests in 0.328s` and `OK` after PyMuPDF, Pillow, numpy, and pydantic were installed. Editorial tiers:

```bash
python3 skills/editorial-studio/tests/test_runner.py --tier all --json /tmp/editorial-tests.json
```

That run exited 0 with 147 passed across tiers 1–4. `--tier tier5` exited 1 (38 tests: 18 passed, 8 failed, 12 errors). Details are in `docs/verified-commands.md`.

When you add a usage example, run it and paste what it printed. Point outputs at a temporary directory so generated SVG and PDF files are not committed.

## Pull requests

Open a pull request and leave it unmerged. In the description, list:

- the files and sections you added
- the commands you ran, with exit codes
- any existing claim that disagreed with the code you read or the command you ran

Keep the description factual. Do not treat a local score as a published benchmark beyond the sentence the tool printed and the file you passed in.
