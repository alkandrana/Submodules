import sys
from pathlib import Path

import yaml


def load_yaml_header(filename: str | Path, scenes_dir: Path) -> dict:
    """
    Load the YAML header from a file.

    Args:
        filename (str | Path): The path to the file.
        scenes_dir (Path): The directory containing the scene files.
    """
    filepath = scenes_dir / filename
    if not filepath.exists():
        print(f"File {filepath} does not exist.")
        return
    with open(filepath, "r") as f:
        content = f.read()
    if content.startswith("---"):
        # Split the content into header and body
        parts = content.split("---", 2)
        if len(parts) >= 3:
            header = parts[1]
            metadata = yaml.safe_load(header)
    else:
        print(f"No YAML header found in {filepath}.")
        return
    return metadata

def list_scene_ids(scenes_dir: Path) -> list:
    """
    List the IDs of all scene files in the given directory.

    Args:
        scenes_dir (Path): The directory containing the scene files.
    """
    scenes_metadata = []
    scene_files = sorted(scenes_dir.glob("*.md"))
    for f in scene_files:
        metadata = load_yaml_header(f.name, scenes_dir)
        if metadata is not None:
            scenes_metadata.append(metadata)
    scene_ids = [metadata.get("scene_id") for metadata in scenes_metadata if metadata.get("scene_id")]
    return scene_ids

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python list_ids.py <book_name>")
        sys.exit(1)

    book_name = sys.argv[1]
    scenes_dir = Path(__file__).parents[1] / "books" / book_name / "manuscript" / "scenes"

    if not scenes_dir.exists():
        print(f"Scenes directory {scenes_dir} does not exist.")
        sys.exit(1)
    scene_ids = list_scene_ids(scenes_dir)
    scene_ids.sort()
    print("Scene IDs:")
    for scene_id in scene_ids:
        print(scene_id)