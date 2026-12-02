---
name: duet-concept-car
description: 'Load only when the user invokes it by name, or when a document marked `genre: concept-car` points here.'
---

# Concept car

A concept car is a document that shows a system the way its author wants it to be. The name comes from the car industry: a concept car is built ahead of the production line, to show the future in a form you can sit in. It is finished as a statement and unfinished as a product.

One thing the name does not mean here: a show car with a faked engine. This concept car is drawn so that it could be built as shown, and it stays honest about the limits of the material. Usually it states an intent, and the bets that pull the code and the specs forward are cut from it. It can also work one option through at full strength before anyone has decided to go there. The header of the document says which.

## What it is

**It describes what ought to be, and why; the specs and the code describe what is.** The document idealizes, in the present tense, as if the system already worked this way. The current state lives elsewhere: in the specs and in the code with its comments. Reality may not match the document, because bringing it there takes time. That gap is the point of the genre, not a documentation bug. So do not "fix" a concept car to match the code, and do not report the code as wrong because it lags behind.

**It is a hypothesis, all of it.** The author assumes that tomorrow three quarters of the document may be rewritten, with radical turns. Nothing in it is protected by being already written, and nothing in the system is protected by being already built.

**It is honest.** It puts on paper the concept as it really stands in the author's head: firm where the author is firm, forked where the author has not chosen, marked `TODO` where the author has not thought. The mark matters: it shows that the place is not thought through, rather than overlooked.

**It is written to be read by its author.** The author writes it by the agent's hand and reads it as an extension of their own memory: one reading brings back how everything is meant to work. So it is kept in the author's language, with the author's words and metaphors, and apart from the sources that agents rework freely. Written to be read does not mean already read. Parts of it may still be waiting for the author's eyes, so do not take a line as approved merely because it is there.

It is not a spec, a plan, a pitch or a history. It holds what the reader needs: what the system should be and why. Who decided it, when, and in which conversation stays out. So do the steps from today's code to the target, and anything that may change tomorrow for everyday reasons; those belong to tickets. Long plans that the design must be able to withstand do belong in it.

## The manner: bold strokes and an eraser

A painter who knows the eraser is at hand cuts reality with rough strokes, and that is how this document is written.

- **Bold.** State the design plainly, without hedging. A stroke may be rough and may be wrong; a timid one gives reality nothing to push against.
- **Forks are welcome.** Where the author has not chosen, write the fork with both arms. Never settle it on the author's behalf to make the text read smoothly.
- **Uneven maturity is the norm.** One part is thought through to a finished design, the next is two strokes and a fork. Keep each at its true resolution: do not invent detail to fill a sketch, and do not blur what is settled. Where it helps, put the status on the thing itself: used in practice, introduced but not verified, only proposed. A status belongs to each thing, not to the document as a whole.
- **Everything is erasable.** When an insight overturns a part, rewrite that part, and do not keep the old text beside the new. An idea that was tried and dropped may stay as one line with the reason, so that it does not come back.

## Working with one

**Reading.** Take it as the target. For what exists today, read the specs and the code.

**Changing it.** You write and redraw it at the author's request, in the manner above, and what you wrote waits for the author's reading. When you see something to change yourself, propose it and explain it instead of editing. A mature document may set a stricter rule in its header, for example that the author has checked every line and nothing changes without their consent; follow the header. Your own ideas go in a separate, clearly marked place until the author accepts them, because the body claims to be the author's concept.

**Writing in it.** Use the present tense and the author's vocabulary. Record the author's thought in its best form and add nothing of your own. Give the reason for a decision, not the story of how it was reached. Keep technical detail to the minimum: "possible", "possible only with a change upstream". Leave a short technical hint only where the next reader would otherwise spend hours repeating an investigation.

**When your work contradicts it.** Reality may have refuted the concept, or the code may need to move. Tell the author which you think it is and let them decide; do not quietly bend either side.

**When you see what it misses.** The document is written from inside one view, so an objection is worth more than agreement. A concept the scheme lacks, an assumption nobody noticed, a field that solved this under another name: say it, even if it fits nowhere in the document's structure, and say what it stands on — something you read, something you know second-hand, or your own reasoning.

**When the author has an insight.** Help redraw, at whatever scale the insight demands. Resistance to change has zero tolerance here, and the agent's form of it is "that would be too large a refactoring". Code is now cheap to redo and insight is the scarce thing, so the size of the rework is not an argument against the insight. It only informs how to land it: rewrite in place, or start a branch that will displace the old line later while the old line goes into maintenance.

**When the specs have caught up.** A concept car with no gap left has stopped pulling. Say so to the author instead of polishing it further.

## Bets come out of it

The target minus the current state is the delta. A bet (a Shape Up pitch, a ticket, an issue) is one piece of that delta, and only at that moment does it get an appetite and its no-gos. After the bet is built, the specs record the new current state, and wherever reality refuted the concept, the concept car changes.

## More than one

A business can keep several concept cars. They relate by meaning, not by text, and are never compared by diff. A **branch** redraws a part of the business and tries to displace what is there. A **subdomain** document covers a part of the whole: a department, a service, an app. A **fork** is someone else taking the idea for their own business. When open choices cross, one document **pins** one combination and is written from inside it. Details are in `references/writing.md`.

## References

| File | Read when |
|---|---|
| `references/writing.md` | writing a concept car from scratch, restructuring one, splitting it into several files, or asking another agent to draft one |
| `references/reviewing.md` | reviewing a concept car |
| `references/background.md` | explaining the genre to someone, or deciding whether a document belongs to it |
