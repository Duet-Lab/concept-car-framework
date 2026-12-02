# Concept Car Framework

A framework for business architecture. Each business keeps a concept car: a bold picture of what it ought to be, drawn ahead of what is built and redrawn when insight comes. An optional layer for [Duet](https://github.com/Duet-Lab/duet).

The repository is at its first draft. It holds one skill so far.

## Skills

Each skill is a folder under `skills/` with a `SKILL.md` in the Anthropic skill format, so it can be loaded by Claude Code, claude.ai and other clients that read that format.

### `duet-concept-car`

The genre of the concept car: a design document that shows a system as it ought to be, ahead of its specs and code, in bold strokes that may be redrawn tomorrow. `SKILL.md` gives the role of such a document and how to read and edit one; the references cover writing one from scratch, reviewing one, and the background of the genre. It never loads by itself. You invoke it by name to write a concept car from scratch, and an agent loads it when the header of an existing concept car points to it. It works on its own, without Duet.

In a Duet workspace, declare it in the manifest, with the name the workspace gives this repository in `git_repos`:

```json
"skills": ["@<repo>.git/skills/duet-concept-car"]
```

## License and name

The code and text are under the [MIT License](LICENSE). The name Concept Car Framework is a trademark; see [TRADEMARK.md](TRADEMARK.md).
