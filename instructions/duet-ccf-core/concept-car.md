---
description: What every session needs to know about the concept car of its workspace
---

## Concept Car Framework

This workspace follows the Concept Car Framework. A business can keep a concept car in `concept-car/` at the workspace root: a bridge between its author and the AI, which says in the author's own language what the author is doing here, built and not yet built. A small business says the same in its entry file and has no folder. `concept-car/INDEX.md` is the entry and the map. If the workspace has no `concept-car/`, nothing below applies.

**Read it before you work on what it describes.** Read `concept-car/INDEX.md` first, and then the documents it lists for the product you are about to touch. A concept car binds the products it describes and nothing else; if `INDEX.md` does not name your product, nothing in the folder binds it.

**What is built unfolds from it.** Specs and code may lag behind the concept car, but they must not contradict it. When the author decides something about the product, the decision goes into the concept car first, with its reason, and only then into the product.

**It settles disputes.** When you disagree with the product, or two agents disagree with each other, look in the concept car: it decides, by the reason it gives. When the concept car is silent or gives no reason, do not choose for the author and do not invent a reason. Take it to the author, let them talk it through, challenge what they say, and then write it down.

**It is the author's.** A line in it is not approved merely because it is there. Before you change or review a concept car, load the `duet-concept-car` skill. Do not load that skill for anything else unless the user asks for it by name.

**Nothing said aloud is dropped.** What comes up in conversation and has not become part of the picture goes into `concept-car/ideas/`, one file per idea, not into the body of the concept car.
