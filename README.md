# Concept Car Framework

A way for one person to keep a concept car: a document, in the author's own language, that says what they are building and why, both the parts already built and the parts still ahead. AI agents read it before they work on what it describes, and the author redraws it when a better idea comes.

It grows out of one person's daily use of [Duet](https://github.com/Duet-Lab/duet) and is developed in the open. It is not a product yet.

## Status: first draft

There are no promises here. The texts change between commits without notice, and nothing in them has been tested beyond the author's own workspaces.

## What is in the repository

- `skills/duet-concept-car/` — a skill in the Anthropic skill format: what a concept car is, and how to read, change, write and review one. Its description keeps it from loading on keywords.
- `instructions/duet-ccf-core/` — text for a system prompt. `concept-car.md` holds the rules every session needs; `ontology.md` holds the words a user organizes their work in; `duet-ccf-core.md` only includes both.

## Installing

Copy the skill folder into your client's skills folder. Paste the text of the fragments you need into the system prompt, without their frontmatter; `duet-ccf-core.md` holds only includes and is useless as plain text. In a Duet workspace, declare the skill the way [Duet's spec](https://github.com/Duet-Lab/duet/blob/main/spec/PRODUCT.md) describes.

`uv run --script tools/check.py` checks that the repository is consistent.
