# Project Template Repository

This repository contains the complete creative universe for the **Dragon's Egg** fantasy series.  
It includes worldbuilding, characters, research, and individual novel projects, all organized within a Git-based workflow designed to minimize friction and support long-form writing.

The goal is to give every novel access to a shared, evolving world while allowing each book to develop on its own branch with its own manuscript, notes, and exports.

---

## 📂 Repository Structure

```

project_title/
├── README.md                 ← You are here
├── PROJECT_STRUCTURE.md      ← Detailed explanation of directories and workflow
│
├── series/         ← High-level overview of the series timeline & major arcs
│
├── worldbuilding/            ← Geography, cultures, history, and systems that define the world
├── characters/               ← Major/minor character sheets and ongoing notes
├── research/                 ← Reference material used for realism and consistency
│
└── novels/                   ← Each novel lives in its own directory (and its own git branch)

```

---

## 🌍 Shared World: Main Branch

All core world content lives on the **main** branch:

- `worldbuilding/` — History, maps, cultures, magic systems, and major lore
- `characters/` — Major and minor character sheets
- `research/` — Real-world references and material supporting the setting
- `series-outline.md` — Macro-view of the entire series arc

The main branch acts as the canonical source of truth for the setting.

---

## 📚 Novel Revisions: Individual Branches

Each draft is developed on its own dedicated branch, where the manuscript and book-specific notes evolve independently from the shared world.

Example workflow:

```bash
# Create a new novel
./new_novel.sh "Storm and Crown"

#Optional: create submodule
cd books/SAC/
git init
gh repo create --> *assumes github-cli installed on computer*


# Switch to the novel's branch
git checkout sac-draft1
```

Each novel directory contains:

```
novels/<novel-name>/
├── manuscript/
|   |-- scenes/
|   |   |-- sac-001.md
|   |-- scratchpad.md
├── notes/
│   ├── scenes.csv
│   └── glossary.md
```

When a draft is complete, its branch can be merged back into `main` to preserve a clean, archived version.

---

## 🪄 Templates and Automation

To streamline creation of new novels, the repo includes (or will include):

- **new_novel.py** — Creates:
  - the novel folder structure
  - initial outline
  - scenes CSV
  - boilerplate notes files

This allows new novel projects to be initialized with a single command, reducing setup time and keeping organizational standards consistent.

---

## 🧭 Suggested Writing Workflow

1. Define a high-level view of the story in `series-outline.md`.
2. Draft worldbuilding and character details on **main**.
3. Use the script to create a new novel branch when ready to begin a book.
4. Draft inside `manuscript.md` files. Use `new_scene.py` to create a new scene file with header.
5. Track scene-level progress using `scenes.csv`. Use `list_scenes.py` to update `scenes.csv`
6. Keep the outline flexible; update it as the story shifts.
7. When the book is finished, merge its branch into `main`.

This workflow provides clarity during drafting, revision, and later continuity checks for sequels.

---

## 🧩 Design Philosophy

- **Everything world-related lives on main.**
- **Each novel gets its own space to breathe.**
- **Git tracks both creative evolution and daily writing progress.**
- **Friction between the writer and the writing is reduced as much as possible.**
- **Documentation supports creativity, not the other way around.**

---

## ✔ Purpose of This Repository

This repo is designed to serve as a unified “creative brain” for the Elyndor universe:

- A consistent and always-available reference
- A version-controlled writing environment
- A framework for multi-book planning
- A home for drafts, revisions, ideas, maps, and timelines
- A long-term archive of creative development

It is both a world bible _and_ a novel factory.

---

