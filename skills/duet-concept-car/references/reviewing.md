# Reviewing a concept car

A review of a concept car asks one question: does this document honestly show the author's concept, in a form that can pull the system forward? Read `SKILL.md` and `writing.md` first; the checks below are those rules turned into questions.

## What a review is not

A reviewer trained on specs will reach for the wrong defects. In this genre the following are not findings:

- **The code does not match.** It is not supposed to. The gap is the point.
- **A part is unfinished.** An honest sketch or an open fork is the genre working as intended. An unmarked gap is a finding; a marked one is not.
- **The change would be large.** The size of the rework is not an argument against the concept.
- **There is no plan, estimate or migration path.** Those belong to the work shaped from the document.
- **A detailed picture with no decision to build it.** A concept car may work one option through before anyone has chosen it. Check that the header says so; do not read the detail as a commitment.

A review is also not a rewrite. Describe what you found, quote the place, say what harm it does, and leave the decision and the edit to the author. The document claims to be the author's concept, and a reviewer who edits it makes that claim false.

## Checks

**1. Ought and is are kept apart.** Look for sentences that describe today's system as if it were the target, and for design choices justified by what the code happens to do ("since the current module does X, we…"). Legacy may appear only as a hard limit that shapes the design, not as a reason to want less.

**2. Each part stands at its true resolution.** Two opposite defects:

- *False precision.* A sketch polished into detail the author never decided: field names, numbers, edge cases that appeared in the writing. Ask of each precise statement whether the author said it.
- *False vagueness.* A settled decision blurred with "could", "might consider", "one option is".

**3. Forks are honest.** Look for places where the text reads as decided but the author has not chosen, and for forks that were closed by whoever wrote the text. Look also for a fork that hides behind one neutral sentence. A fork should show both arms.

**4. The strokes are bold.** Hedging, lists of options without a position where the author has one, and caution added to be safe all weaken the document. A stroke that turns out wrong can be erased; a timid one never gets tested.

**5. Nothing of the wrong genre crept in.** History ("we first thought…", "decided on…"), migration steps, schedules, appetite and no-gos, exact contracts that belong in the specs, detail that may change tomorrow for everyday reasons. A discarded idea kept with its reason is not history and is not a finding.

**6. Decisions carry their reasons.** Every decision has its reason, said so that a reader could have reached the decision alone. A decision with no reason cannot settle a dispute, cannot be weighed against the next insight, and leaves the reader with nothing to act on where the text is silent. Report each one as a question for the author; do not supply the reason yourself. Check that each reason leads back to the stated values, to what the decision gives the person who lives with the system, and not to a property visible only from inside the code.

**7. Statuses are true.** Where items carry a status, check it against what the item has actually survived. "Used in practice" on something that was only proposed is the most damaging form of false precision, because later work will lean on it.

**8. The concept is the author's.** Look for the agent's ideas written into the body as if the author held them. They belong in the "not accepted" section until the author takes them. Check that the author's own words and metaphors survived the writing and were not replaced with tidier ones.

**9. It is grounded.** A concept car is not fantasy. Where the design stands on a platform or a hard technical limit, the limit should be named, and a claim that contradicts it is a finding. In the other direction, look for detail that only serves implementation and does not define the thing described. Judge it by what the document is about: an invariant in an architecture is the picture itself, while the same paragraph in a UX concept is a technical design that belongs elsewhere.

**10. One concept, one name.** Check the vocabulary inside the document and against the glossary of its sibling documents. Two names for one concept, or one name for two, will split the system later.

**11. The whole can be held in one reading.** The author uses the document to recover the full picture. If the picture is buried, if a reader has to assemble it from scattered sections, or if the document has outgrown one file without being split, say so.

**12. The header does its work.** The `genre: concept-car` marker and the status block are present (in a multi-file `concept-car/` folder, `INDEX.md` holds the full status block and map, while every slice file keeps `genre: concept-car` in its frontmatter and points to `INDEX.md` and `duet-concept-car`; raw files in `ideas/` do not carry `genre: concept-car`). The header says where the current state is described, whether the document is an intent or an exploration, and names the branch relation and the pin when they apply. If the header claims that the author has checked every line, treat that as a claim: text that the author plainly has not read makes it false. A reader who has never heard of the genre should learn from the header alone how to treat the file.

**12a. The map binds products.** `INDEX.md` names, for each product, which documents an agent must read before touching it, and states any fork plainly. A product whose binding documents cannot be told from the map is a finding.

**13. What is already built.** A part that the specs have caught up with stays in the document and is not a finding: the author reads it there, with its reasons. Name such parts only so that the author knows which ones no longer produce work.

**14. The product can be derived from it.** Where a product already exists, look for decisions that live only in the code or the specs and that the document neither states nor explains. Each one is a gap in the concept car, not a defect to correct in the product: report it, and do not change the product to your own taste.

## What the document does not see

The checks above test the document against its own genre. The second half of a review looks from outside. Everything in a concept car is written from inside one view, and the questions it asks are the ones its author managed to ask. A reviewer is most useful with the ones the author could not:

- a concept without which the scheme is incomplete;
- an assumption that was taken on without being noticed;
- a part of the matter that the document never mentions;
- a field where this problem was already solved under another name.

Everything is open to revision here: the definitions, the values, the vocabulary, the structure of the document itself. An objection is worth more than agreement. Such an observation does not have to fit the structure of the document. It only has to say what it stands on: something you read, something you know second-hand, or your own reasoning.

## Writing the response

When you disagree with the product, look for the answer in the concept car first: if it states the decision and the reason, the matter is settled, and what you can contest is the reason. If it does not, the finding is the missing reason. Order the findings by harm to the concept, not by position in the file. For each one give the quoted place, which check it fails, and what goes wrong if it stays. Separate what you verified, such as a contradiction with a platform limit that you checked, from what you only suspect, such as a statement that looks invented. A suspicion is a question to the author, since only the author knows what they decided.

Keep the two halves apart in the response. A failed check says that the document misstates the author's concept. An observation from outside, including a design you think is better, says that the concept itself could change. It is yours, it is marked as yours, and it enters the document only if the author takes it.
