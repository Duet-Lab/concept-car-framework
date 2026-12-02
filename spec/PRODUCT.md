# Concept Car Framework: product specification

This document describes what the repository holds today. The README is the entry point; this is the specification.

## What the product is

A framework for business architecture, delivered as text for AI agents: one skill and a set of system-prompt fragments. A concept car is a bridge between a person and the AI that works with them: it says, in the person's own language, what they are doing in a business, built and not yet built. The product tells an agent how to read such a document, how to change it, and how to work on a product that unfolds from it.

The product contains no concept car. A concept car is written in its author's own language and holds unfiltered thinking, so it is private by nature and never lives in a public repository. What a reader of this repository gets is the specification and the product.

## The skill

`skills/duet-concept-car/` follows the Anthropic skill format.

| File | Content |
|---|---|
| `SKILL.md` | What a concept car is, the manner it is written in, and how to read and change one |
| `references/writing.md` | Writing one from scratch: the header, the frame, growth into a folder, relations between concept cars |
| `references/reviewing.md` | Reviewing one: what is not a finding, the checks, the view from outside |
| `references/background.md` | Where the genre comes from and how to tell whether a document belongs to it |
| `agents/openai.yaml` | Codex policy: implicit invocation allowed |

**Loading.** The skill does not load on keywords. Its description names two occasions: the user invokes it by name, or an agent is working with a concept car (`folder-type: concept-car` or a document whose opening names the skill). An agent that pulls in a skill nobody asked for costs the user context and attention, so the decision to load stays with the user or with the document in hand. Implicit invocation is allowed in the Codex policy only so that the second occasion works.

## The system-prompt fragments

`instructions/duet-ccf-core/` holds what must act in every turn, for an agent that works on a product without opening the concept car.

| File | Content |
|---|---|
| `concept-car.md` | Read the concept car before working on what it describes; what is built must not contradict it; it settles disputes by its reasons; ideas said aloud go to `concept-car/ideas/` |
| `ontology.md` | The words a user organizes their life in, mapped onto the platform's workspaces |
| `duet-ccf-core.md` | Entry that includes both |

The fragments use no template variables. `ontology.md` duplicates the Ontology section of Duet's `duet-core` prompt, which still carries it; a prompt built on that core includes `concept-car.md` alone.

## The conventions the product defines

- **Place.** A concept car lives in `concept-car/` at the root of a workspace. `concept-car/INDEX.md` is the entry: the opening and the list of documents.
- **Marker.** `concept-car/INDEX.md` carries `folder-type: concept-car` in its frontmatter (without repeating the folder name in `description`). Sibling documents inside `concept-car/` carry no frontmatter and start with a one-line pointer to `INDEX.md`.
- **Opening.** In plain prose (without callout banners), the opening says what the document shows and which product it governs, that it is open to revision, where the current state is described, whether it is an intent or an exploration, whether the author has checked it, and that the `duet-concept-car` skill describes how agents work with it.
- **Ideas.** `concept-car/ideas/` holds one file per idea, with `status`, `description` and `origin` in its frontmatter, and `folder-type: collection` on `concept-car/ideas/INDEX.md`.
- **Reasons.** Every decision in a concept car carries its reason. A product decision goes into the concept car first and into the product second.

## Installing in a Duet workspace

The manifest declares the repository under `git_repos` and names the skill under the agent's `skills`. The prompt template includes a fragment by its alpha path:

```
{{> @<repo>.git/instructions/duet-ccf-core/duet-ccf-core.md}}
```

Outside Duet the skill folder is copied into the client's skills directory, and the fragment is pasted into the system prompt.

## Not in the product

- No tool creates the `concept-car/` folder or checks a document against the conventions.
- No check compares a product with its concept car.
- The split between the platform prompt and the ontology is done in this repository only; Duet's own prompt has not changed.
