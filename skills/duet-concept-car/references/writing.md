# Writing a concept car

How to write a concept car from scratch, grow it, and place it among others. The role of the document and the manner of writing are in `SKILL.md`; this file assumes you have read it.

## Before the first line

Four things decide the shape of the document. Take them from the author's words. Where the author has not said, ask rather than assume: a concept car built on an invented premise shows someone else's concept.

- **Whose head it is for.** The author reads it to hold the whole in one pass. Write in the language the author thinks in.
- **What it is about.** In the author's own words: what they are doing here, and which product or prototype it governs.
- **Where the current state lives.** Which specs or README describe what exists today, so the opening can point there and the document can stay free of exact contracts.
- **The pin.** Which open choices the document assumes as made (see "Pins" below).

## No list of kinds

There is no typology of concept cars and no fixed set of sections. A business does something and has outputs; the concept car says, in its author's language, what the author is doing here. How it splits into parts is decided on the spot, when one text stops being readable in one pass. A typology drawn from the few documents written so far would become a grid that every new one is forced into.

## Style: connected prose, no bureaucratic furniture

A concept car is the author's extension of memory, meant to be read in raw Markdown as calm, connected prose. Write about the thing itself and its reasons — never as a session log, a third-person report on what the author said in chat, or a set of instructions barked at bots. Keep callout banners, disclaimer boxes, routing tables for agents, and git-status excuses out of it.

## The opening

In a workspace, a concept car lives in `concept-car/` and its `INDEX.md` carries a one-line frontmatter `folder-type: concept-car` (with no `description` field repeating the folder name). Outside a workspace folder, a standalone single file needs no frontmatter at all.

Open `INDEX.md` (or the standalone file) with calm paragraphs in the document's language — modeled on a human architectural preamble, not a disclaimer stamp:

```markdown
---
folder-type: concept-car
---

# <Title>

This is the concept car of <the system>. It expresses an intent — what <the system>
ought to be — and stays open to revision. What is built may not match it, because
bringing the code to it takes time; what is already done is described in <README or specs>.

This document is written for <author>'s own reading, in their language and apart
from the sources that agents rework: through it they understand and recall how
everything is meant to work. <Either: Every line has been checked by <author>, and
nothing changes without their consent — Or: This draft was assembled by AI from
conversation and still awaits <author>'s line-by-line check.> How AI agents work
with documents of this kind is described in the `duet-concept-car` skill.

This is conceptual documentation, not a chronicle: it holds only what the reader
needs — what the system should be and why. Who decided it, when, and in which ticket
is not written here; neither is the work of bringing today's code to it or anything
that may change tomorrow. Unfinished places are marked `TODO`.
```

Adapt the sentences naturally to the case at hand instead of pasting stiff boilerplate:

- **Intent or exploration.** When the document works one option through at full strength before any decision to go there, say so plainly in the first paragraph instead of calling it an intent.
- **How far reality is, and where the content comes from.** When nothing matches yet, or when practiced rules sit next to fresh hypotheses from one conversation, state that plainly in a sentence.
- **Relation and pin.** When this concept car is a branch of another business or pins one cell of an open fork, state that in plain prose in the opening or right below it.
- **Keep the quiet reference to `duet-concept-car`.** The skill never loads on keywords, so naming it in `INDEX.md` (together with `folder-type: concept-car`) is what brings an agent to these rules when no workspace prompt already did.

## Where it lives

Keep the document with the author's own working materials, apart from the sources that agents rework and out of any public repository: it is written in the author's own language and holds unfiltered thinking, so it is private by nature. What goes out is the product and its public specifications. By default, put it in `concept-car/` at the root of the business workspace, starting with `concept-car/INDEX.md`. Raw ideas spoken aloud that have not yet reached a concept sit beside it in `concept-car/ideas/`, one file per idea, with their own `status` / `description` / `origin` frontmatter. Agents rewrite code and their own instructions freely; the concept car is the author's and is redrawn at the author's request.

## The frame

The body depends on what the document is about. Around it, these parts have recurred in the documents written so far. They are a record of what was seen, not a form to fill. Use the ones the document needs and skip the rest; an empty section added for completeness is a small lie about how far the thinking has gone.

1. **The picture in one view.** The whole idea in a paragraph, a sketch or a diagram, so the reader can sit in the car before reading about its parts. When the thing itself needs defining, start there, and let the parts of the document follow from the definition.
2. **Values.** What every decision is judged by: what it gives the person who lives with the system. Properties visible only from inside the code cost that person nothing and decide nothing by themselves. Turned into questions, the values become the test each later decision has to pass.
3. **Frame.** The hard outside conditions, and what is deliberately left out.
4. **Vocabulary.** The concepts, one name and one definition each, and how they connect, before the rules that use them.
5. **The body**, with the reason beside each decision. Where the author gave a decision without a reason, talk it through with them until they have said all they have to say, and challenge what they say before you write it down. If the reason stays unknown, mark the place `TODO` and do not invent one.
6. **Feasibility notes**, when the design stands on someone else's platform or on a hard technical limit. One line per element: "works today", "possible", "possible only with a change upstream". Add a short hint only where the next reader would otherwise repeat a long investigation. A concept car is not fantasy, so limits of the material that shape the design belong in it. Technical design belongs in it only where the technical design is what the document is about, as in an architecture.
7. **Discarded.** Ideas that were tried or weighed and dropped, one line each with the reason. This is not history: it keeps a rejected idea from coming back unexamined.
8. **Open.** Forks and `TODO`s, either at the place they concern or gathered here. A document that invites outside reading can end with the widest question: what does this picture not see?
9. **Not accepted: the agent's proposals.** Ideas of yours that the author has not taken, named as yours. They stay out of the body until accepted, because the body claims to be the author's concept.

## Status on each thing

Parts of one document differ in how far they can be trusted, and the reader should not have to guess. Where a document collects many items of the same kind, such as methods, rules or components, give each its status: where it comes from and what it has survived. A scale that has worked: used in practice; introduced but not verified; only proposed; discarded, with the reason. The status sits on each thing, never on the document as a whole, and it changes when practice or a check changes it.

A status is a claim about evidence, so do not raise it to make the document look finished. Say what an item rests on: practice, a check that was run, or research, and for research whether it was read or is known second-hand.

## What stays out

- **History.** Who decided what, when, and in which conversation. The reason for a decision stays; the story of reaching it does not.
- **Migration and repo housekeeping.** How to get from today's code to the target, which file in a repo currently lags by a word, or routing tables for bots. Those belong to tickets, specs, or workspace notes.
- **What may change tomorrow for everyday reasons.** Versions, current workarounds, the state of a task. These belong to tickets.
- **Appetite, no-gos, schedule.** They belong to a proposal for work and are set when it is shaped.
- **The exact contract of what is built.** Signatures, formats, error codes and current workarounds belong to the specs. The built parts themselves stay in the picture, at the level of what they are and why: the author reads the concept car and not the specs.

Long plans are the opposite case and belong in. If the system must one day survive a move to other hardware or a tenfold load, the concept car is drawn so that it can, and says so.

## From target to check

A part that has settled into exact rules can be checked by a program: a linter that compares the code or the data layout with the concept car. It shows red wherever the code has not arrived yet. That red is the remaining work made visible, not a fault in the document or in the linter.

## Growing

A concept car starts as one file in rough strokes, on the slice where the author's thought is sharpest: in a workspace that uses the folder convention, that first file is `concept-car/INDEX.md`; outside one, any single file is enough. Do not create a folder of empty files for the slices nobody has thought about yet.

The whole is meant to be read in one pass, so each file stays concise. Raw material it grew from, such as research notes or transcripts, lives elsewhere and is found by name when needed.

When a second part crystallizes beside the first, split the body into sibling files inside `concept-car/` while keeping `INDEX.md` (`folder-type: concept-car`) as the entry with the opening and a plain list of documents. Sibling files inside `concept-car/` carry **no YAML frontmatter**: each starts straight with `# <Title>` and a quiet one-line pointer (`What this concept car is and how to read it — [INDEX.md](INDEX.md).`). Add a shared glossary file when the files start needing common names, not before.

Distinguish two ways a folder splits. **Views** (such as UX, architecture, ontology, or methodology) describe the *same* system from different angles; because they talk about the same entities, a shared glossary is what keeps a UX document and an architecture document from silently inventing incompatible models. **Subdomains** cover distinct parts of the business side by side (see below) and touch mainly at their boundaries.

## Several concept cars in one business

Concept cars relate by meaning. They can differ down to the table of contents, so a diff between them says nothing. State the relation in `INDEX.md` in plain prose instead.

**Branch.** The root idea of the business stays, and the branch redraws a part of it, aiming to displace what is there. A branch is how an insight lands when the existing line already carries load: the old line goes into maintenance, the branch takes the full effort, and it may take over in a month or in three years. A branch that is worked on is worked on at full strength, not as a hedge. When it wins, it becomes the main line; there is no merge of texts.

**Subdomain.** A business may consist of departments, services or apps, and each can have a concept car of its own. Their relation to the root document is that of a subdomain to its domain: part and whole, living side by side, not competing.

**Fork.** Someone takes the idea to build their own thing, under their own ownership. In open source this is a relation to welcome. Redrawing your own whole business is still a branch, not a fork.

## Pins

A concept car usually describes and justifies a concrete product or prototype. When an open fork has several axes — for example, which direction to take and which platform to build on — a concept car is written from inside one world: it **pins** one combination, while `concept-car/INDEX.md` states the full fork in plain prose and says clearly which product or prototype each pin governs (and what it does not bind). The other combinations stay in the background, and each gets its own document if and when it is worked through.

A pin's output can be no more than the ideas and the concept car itself; a piece of research, in a folder or at first just a ticket; or something built, a quick prototype outside git or a project in git. Add folders for these as the concept car grows, not ahead of it, and resolve forks as early as you can.

Do not merge competing worlds into one text. A document that says "if we chose A then this, and if B then the opposite" in every section has lost the boldness that makes the genre work, and nobody dares erase one world for fear of damaging the other. The same fact can be a blocker under one pin and a ready building block under another.

## Asking another agent to draft one

The words of the request steer the result. "Spec", "design doc" or "RFC" pull toward schemas and API signatures. "PRD" pulls toward user stories and priority tables. "Vision" pulls toward a manifesto with no screen in it. "Shape Up pitch" makes the agent invent an appetite and close the author's forks. Give the genre in words that carry its manner:

> Write a concept car for `<the system>` in clean, connected prose without bureaucratic callouts: mixed-fidelity, strong opinions loosely held. Describe how the system ought to be and why, in bold present-tense strokes free from legacy (`specs/` and code hold exact current contracts). Keep each part at its true resolution: write settled parts with full precision and their reasons, show unresolved places openly as forks or `TODO`s without faking certainty, and treat the whole canvas as erasable.

Give the agent this skill as well, so that it knows the car is drawn to be built and that the draft waits for the author's reading.
