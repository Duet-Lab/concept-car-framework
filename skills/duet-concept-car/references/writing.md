# Writing a concept car

How to write a concept car from scratch, grow it, and place it among others. The role of the document and the manner of writing are in `SKILL.md`; this file assumes you have read it.

## Before the first line

Four things decide the shape of the document. Take them from the author's words. Where the author has not said, ask rather than assume: a concept car built on an invented premise shows someone else's concept.

- **Whose head it is for.** The author reads it to hold the whole in one pass. Write in the language the author thinks in.
- **The subject.** What the document is about: an architecture, a methodology, a product or UX concept, a part of the business.
- **Where the current state lives.** Which specs and code describe what exists today, so the header can point there and the document can stay free of it.
- **The pin.** Which open choices the document assumes as made (see "Pins" below).

## Genre and subject

A concept car has two independent axes.

The **genre** is constant. It fixes the relation to reality (what ought to be, ahead of the specs), the manner (bold strokes, honest forks, uneven maturity, everything erasable) and the frame of the document.

The **subject** fills the body, and each subject brings its own sections:

| Subject | What the body is made of |
|---|---|
| Architecture | subsystems, processes, data, invariants |
| Methodology | values, methods with how far each is proven, rules for choosing among them |
| Product or UX concept | the picture of the screen, metaphors, how attention moves, the key workflows |

These are examples, not a closed list. A business is never exhausted by one subject. A product has a UX, an ontology behind the screen, an execution model, and each can get its own concept car when the author's thought reaches it.

## The header

Every concept car opens with the same two things, because the header is the only part every reader is sure to see. It tells a person or an agent who has never heard of the genre how to treat the file.

```markdown
---
genre: concept-car
subject: <architecture | methodology | UX concept | …>
---

# <Title>

> **Concept car.** This document shows <the system> as it ought to be and stays
> open to revision. <What exists today> may not match it, because getting there
> takes time; what is already done is described in <the specs>. It is written
> for <author>'s own reading. It holds what the system should be and why, not
> who decided it and when, and not the work of getting there. A place that is
> not thought through is marked `TODO`. How to read and change a document of
> this genre is in the `duet-concept-car` skill: load it before you edit.
```

Keep `genre: concept-car` exactly as written, since tools and agents match on it. Keep the last sentence too: the skill never loads by itself, so this pointer is the only thing that brings an agent to the rules before it edits. Write the rest in the document's language, and keep every statement of the block: each one stops a reader from a particular mistake.

Then say how the document stands, one line each where it applies:

- **Intent or exploration.** Whether the author means to build this, or is working one option through at full strength before any decision to go there.
- **How far reality is.** For example, "today no part of the system matches it".
- **Where its content comes from.** For example, from practice and from one discussion, when the two differ in how far they can be trusted.
- **Who changes it.** A document is written to be read by its author, which does not mean the author has read all of it. A mature one can say more: that the author has checked every line, and that an agent only proposes a change and nothing changes without the author's consent. State this only when it is true.
- **Relation.** Which document this one branches from and what it changes.
- **Pin.** Which open choices it assumes as made.

## Where it lives

Keep the document with the author's own working materials, apart from the sources that agents rework. Agents rewrite code and their own instructions freely; the concept car is the author's and is redrawn at the author's request. Putting it among files that agents edit as a matter of course invites edits nobody asked for.

## The frame

The body depends on the subject. Around it, these parts recur. Use the ones the document needs and skip the rest; an empty section added for completeness is a small lie about how far the thinking has gone.

1. **The picture in one view.** The whole idea in a paragraph, a sketch or a diagram, so the reader can sit in the car before reading about its parts. When the subject itself needs defining, start there, and let the parts of the document follow from the definition.
2. **Values.** What every decision is judged by: what it gives the person who lives with the system. Properties visible only from inside the code cost that person nothing and decide nothing by themselves. Turned into questions, the values become the test each later decision has to pass.
3. **Frame.** The hard outside conditions, and what is deliberately left out.
4. **Vocabulary.** The concepts, one name and one definition each, and how they connect, before the rules that use them.
5. **The body**, by subject, with the reason beside each decision.
6. **Feasibility notes**, when the design stands on someone else's platform or on a hard technical limit. One line per element: "works today", "possible", "possible only with a change upstream". Add a short hint only where the next reader would otherwise repeat a long investigation. A concept car is not fantasy, so limits of the material that shape the design belong in it; a technical design does not.
7. **Discarded.** Ideas that were tried or weighed and dropped, one line each with the reason. This is not history: it keeps a rejected idea from coming back unexamined.
8. **Open.** Forks and `TODO`s, either at the place they concern or gathered here. A document that invites outside reading can end with the widest question: what does this picture not see?
9. **Not accepted: the agent's proposals.** Ideas of yours that the author has not taken, named as yours. They stay out of the body until accepted, because the body claims to be the author's concept.

## Status on each thing

Parts of one document differ in how far they can be trusted, and the reader should not have to guess. Where a document collects many items of the same kind, such as methods, rules or components, give each its status: where it comes from and what it has survived. A scale that has worked: used in practice; introduced but not verified; only proposed; discarded, with the reason. The status sits on each thing, never on the document as a whole, and it changes when practice or a check changes it.

A status is a claim about evidence, so do not raise it to make the document look finished. Say what an item rests on: practice, a check that was run, or research, and for research whether it was read or is known second-hand.

## What stays out

- **History.** Who decided what, when, and in which conversation. The reason for a decision stays; the story of reaching it does not.
- **Migration.** How to get from today's code to the target. That is the work of bets.
- **What may change tomorrow for everyday reasons.** Versions, current workarounds, the state of a task. These belong to tickets.
- **Appetite, no-gos, schedule.** They belong to a bet and are set when the bet is cut.
- **The current state.** It lives in the specs and the code. Restating it here creates a second description that will drift.

Long plans are the opposite case and belong in. If the system must one day survive a move to other hardware or a tenfold load, the concept car is drawn so that it can, and says so.

## From target to check

A part that has settled into exact rules can be checked by a program: a linter that compares the code or the data layout with the concept car. It shows red wherever the code has not arrived yet. That red is the remaining work made visible, not a fault in the document or in the linter.

## Growing

A concept car starts as one file in rough strokes, on the slice where the author's thought is sharpest. Do not create a folder of empty files for the slices nobody has thought about yet.

The whole is meant to be read in one pass, so the document stays short. Raw material it grew from, such as research notes or transcripts, lives elsewhere and is found by name when needed.

When a second subject crystallizes beside the first, the file becomes a folder: an entry file that says what the genre is and how to read it, with a map of the documents; a glossary; and one file per slice or part. The glossary is what holds different subjects together. When a concept has one name and one definition there, a UX document and an architecture document can each describe their own side of it without contradicting each other.

## Several concept cars in one business

Concept cars relate by meaning. They can differ down to the table of contents, so a diff between them says nothing. State the relation in the header in a line or two instead.

**Branch.** The root idea of the business stays, and the branch redraws a part of it, aiming to displace what is there. A branch is how an insight lands when the existing line already carries load: the old line goes into maintenance, the branch takes the full effort, and it may take over in a month or in three years. A branch that is worked on is worked on at full strength, not as a hedge. When it wins, it becomes the main line; there is no merge of texts.

**Subdomain.** A business may consist of departments, services or apps, and each can have a concept car of its own. Their relation to the root document is that of a subdomain to its domain: part and whole, living side by side, not competing.

**Fork.** Someone takes the idea to build their own thing, under their own ownership. In open source this is a relation to welcome. Redrawing your own whole business is still a branch, not a fork.

## Pins

A line of work often stands on several open choices at once: which direction to take, which platform to build on. A concept car is written from inside one world, so it pins one combination and says so in its header. The other combinations stay in the background, and each gets its own document if and when it is worked through.

Do not merge the worlds into one text. A document that says "if we chose A then this, and if B then the opposite" in every section has lost the boldness that makes the genre work, and nobody dares erase one world for fear of damaging the other. The same fact can be a blocker under one pin and a ready building block under another.

## Asking another agent to draft one

The words of the request steer the result. "Spec", "design doc" or "RFC" pull toward schemas and API signatures. "PRD" pulls toward user stories and priority tables. "Vision" pulls toward a manifesto with no screen in it. "Shape Up pitch" makes the agent invent an appetite and close the author's forks. Give the genre in words that carry its manner:

> Write a concept car for `<subject>`: mixed-fidelity, strong opinions loosely held. Describe how the system ought to be in bold present-tense strokes, free from legacy; the specs and the code hold what exists today. Keep each part at its true resolution: write settled parts with full precision, show unresolved places openly as forks or `TODO`s without faking certainty, and treat the whole canvas as erasable.

Give the agent this skill as well, or the header above, so that it knows the car is drawn to be built and that the draft waits for the author's reading.
