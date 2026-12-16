import json
import sys
from pathlib import Path


def create_novel_home(novel_id, books_dir):
    novel_dir = books_dir / novel_id
    novel_dir.mkdir(exist_ok=True)
    print(f"Created directory: {novel_dir}")
    return novel_dir


def create_novel_structure(novel_dir):
    manuscript_dir = novel_dir / "manuscript"
    manuscript_dir.mkdir()
    scenes_dir = manuscript_dir / "scenes"
    scenes_dir.mkdir()
    notes_dir = novel_dir / "notes"
    notes_dir.mkdir()
    pics_dir = notes_dir / "pics"
    pics_dir.mkdir()
    gitkeep = pics_dir / ".gitkeep"
    gitkeep.touch()  # Create an empty .gitkeep file to track the directory in git
    print("Created subdirectories: 'manuscript/scenes' and 'notes/pics'")


def create_novel_json(novel_dir, novel_id):
    novel_json = {
        "id": novel_id,
        "volume": 1,
        "title": "",
        "series": "",
        "word_count": 0,
        "target_wc": 100000,
        "structure": "catalyst",
        "status": "skeleton",
        "protagonist": "",
        "summary": "",
    }
    novel_json_file = novel_dir / "novel.json"
    with open(novel_json_file, "w") as f:
        json.dump(novel_json, f, indent=4)
    print(f"Created novel.json file: {novel_json_file}")


def create_placeholder_files(novel_dir):
    manuscript_dir = novel_dir / "manuscript"
    notes_dir = novel_dir / "notes"

    scratchpad = manuscript_dir / "scratchpad.md"
    scratchpad.touch()
    print(f"Created scratchpad file: {scratchpad}")

    plotter = notes_dir / "plotter.csv"
    with open(plotter, "w") as f:
        f.write("sequence,code,name,wordcount,tsf,pot,plotline,status,beat\n")
    print(f"Created plotter file: {plotter}")


def main():
    if len(sys.argv) < 2:
        print("Usage: new_novel.py <novel_name>")
        sys.exit(1)

    novel_id = sys.argv[1]
    books_dir = Path(__file__).parents[1] / "books"

    if not books_dir.exists():
        print(f"Error: Directory '{books_dir}' does not exist.")
        sys.exit(1)

    print(f"Novel directory: {books_dir / novel_id}")
    # Create the novel directory
    novel_dir = create_novel_home(novel_id, books_dir)

    # Create subdirectories for chapters and assets
    create_novel_structure(novel_dir)

    # Create the novel.json file
    create_novel_json(novel_dir, novel_id)

    # Create placeholder files for the novel
    create_placeholder_files(novel_dir)

    print("Novel structure created successfully.")


if __name__ == "__main__":
    main()
