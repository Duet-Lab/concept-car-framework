# Concept Car Framework

A framework for business architecture. A business keeps a concept car: a bridge between its author and the AI that works with them. It says, in the author's own language, what the author is doing here, built and not yet built, and it is redrawn when insight comes.

**What is here today.** One skill and one system-prompt fragment, both at their first draft. It works on its own, with or without [Duet](https://github.com/Duet-Lab/duet).

**What is being built.** An optional layer for Duet, in which the vocabulary of businesses comes from this framework and not from the platform. That is a goal: today Duet's base prompt still carries that vocabulary for everyone.

The specification is [spec/PRODUCT.md](spec/PRODUCT.md): what the repository holds and the conventions it defines.

## Skills

Each skill is a folder under `skills/` with a `SKILL.md` in the Anthropic skill format, so it can be loaded by Claude Code, claude.ai and other clients that read that format.

### `duet-concept-car`

The genre of the concept car: a document that says in its author's own language what a system is meant to be, the built and the not yet built, and why. `SKILL.md` gives the role of such a document and how to read and edit one; the references cover writing one from scratch, reviewing one, and the background of the genre. It is not meant to load on keywords. Its description gives an agent two occasions only: you invoke it by name, or you are working with an existing concept car (`folder-type: concept-car` or a document whose opening names the skill).

The first call is `/duet-concept-car` with what you want to draw. The result is one file, or `concept-car/INDEX.md` (`folder-type: concept-car`) in a Duet workspace: a clean prose opening that says how to treat the document, and the first strokes.

In a Duet workspace, declare it in the manifest, with the name the workspace gives this repository in `git_repos`:

```json
"skills": ["@<repo>.git/skills/duet-concept-car"]
```

## Instructions

`instructions/duet-ccf-core/` is the part of the framework that acts in every turn: fragments for the system prompt of an agent in a workspace that follows the framework.

| File | What it gives a session |
|---|---|
| `concept-car.md` | When to read the concept car, that what is built must not contradict it, and how a dispute is settled |
| `ontology.md` | The words a user organizes their life in — business, holding, business area, business desk — mapped onto the platform |
| `duet-ccf-core.md` | Both of the above, for a prompt built on a platform core that carries no ontology |

A Duet workspace whose manifest declares an `agent` includes a file in its prompt template:

```
{{> @<repo>.git/instructions/duet-ccf-core/duet-ccf-core.md}}
```

Duet's own `duet-core` prompt still carries the ontology today. A prompt built on it includes `concept-car.md` alone.

## License and name

The code and text are under the [MIT License](LICENSE). The name Concept Car Framework is a trademark; see [TRADEMARK.md](TRADEMARK.md).
