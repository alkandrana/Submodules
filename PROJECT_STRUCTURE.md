# Elyndor World Project Structure

This repository contains all creative materials for the *Elyndor* fantasy universe, including manuscripts, worldbuilding documents, and research materials. Each branch corresponds to a specific novel, while `main` serves as the canonical world bible.

---

## 🌍 Repository Overview

```
elyndor-world/
├── README.md
├── PROJECT_STRUCTURE.md
│
├── series/
|   |-- novel-details.md
|   |-- plotter.csv
│
├── worldbuilding/
│   ├── geography.md
│   ├── cultures.md
│   ├── history.md
│   ├── magic-system.md
│   └── world-map.png
│
├── character-list.csv
│
├── research/
│   ├── medieval-architecture.md
│   └── herbal-medicine.md
│
└── books/
    ├── SAC/
    │   ├── manuscript/
    |   |   |-- scenes
    |   |   |-- scratpad.md
    │   ├── notes/
    │   │   └── glossary.md
    |   |   |-- pics/
```

---

## 🧭 Branching Workflow

- **`main` branch** – The official world bible. Contains canonical worldbuilding, character records, and the overarching *series-outline.md*.
- **Revision branches** (e.g., `storm-and-crown`, `river-and-flame`) – Used for trying out revisions that I'm not certain about yet.

### Example Workflow
```bash
# Start a new novel branch
git checkout -b sac-draf1

# Work on manuscript and related lore
git add novels/SAC/
git commit -m "Added Chapter 8: The Ruins Beneath the Sky Temple"

# Merge new lore back into main
git checkout main
git merge sac-draft1
```

---

## 🏷️ Tagging Drafts and Releases

Use Git tags to track milestone versions of each manuscript.

```bash
git tag -a storm-v1.0 -m "Storm and Crown - First Complete Draft"
git push origin storm-v1.0
```

You can view your draft timeline using your Git alias:
```bash
git timeline
```

---

## 🧾 Suggested Git Aliases

Add to your `~/.gitconfig`:

```ini
[alias]
  writing = log --oneline --graph --decorate --stat
  timeline = log --pretty=format:"%C(yellow)%h %Cgreen%ad %Creset%s" --date=short
  booklog = log --oneline novels/
  worldlog = log --oneline worldbuilding/ characters/
```

---

## 📚 Series Outline (series-outline.md)

Use this file to track the official chronology and key plot points across all novels.

### Example Structure
```markdown
# Elyndor Series Outline

## Book I: *The Storm and the Crown*
- **Major Plotline:** A kingdom divided between sea and storm.
- **Key Themes:** Duty, sacrifice, and the cost of loyalty.
- **Continuity Notes:** Introduces the Sky Temple and the Southern Reaches.

## Book II: *The River and the Flame*
- **Major Plotline:** A rebellion born in the ashes of the old empire.
- **Key Themes:** Identity, power, and rebirth.
- **Continuity Notes:** Expands on Elyndor’s underworld and spirit magic.

## Future Plans
- *The Veil and the Stars* — tentative third novel, post-Ascension era.
```

---

## 🪶 Best Practices

- Commit world changes separately from manuscript updates for cleaner history.
- Merge relevant lore changes back into `main` after each major draft.

---

## 🧩 Optional Extensions

- Include your custom fonts: *Alegreya* (body) and *Your Royal Majesty* (titles).
- Create `art/` for concept sketches, maps, or character portraits.
- Add `CHANGELOG.md` to track major creative milestones (draft completions, rewrites, etc.).
