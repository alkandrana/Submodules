import csv
import sys
from pathlib import Path

import pandas as pd

from list_ids import load_yaml_header


def load_scene_data(scenes_dir: Path) -> list:
    """
    Load the scene data from all scene files in the given directory.

    Args:
        scenes_dir (Path): The directory containing the scene files.
    """
    scenes_metadata = []
    scene_files = [f for f in scenes_dir.iterdir() if f.is_file() and f.suffix == ".md"]
    for f in scene_files:
        metadata = load_yaml_header(f.name, scenes_dir)
        if metadata is not None:
            scenes_metadata.append(metadata)
    scenes_metadata.sort(key=lambda x: x.get("scene_order", 0))
    return scenes_metadata


def list_scene_data(metadata: list[dict[str, str | int]]) -> None:
    """
    Print the scene data in a readable format.

    Args:
        metadata (list): A list of dictionaries containing scene metadata.
    """
    df = pd.DataFrame(
        metadata,
        columns=[
            "scene_order",
            "scene_id",
            "scene_name",
            "word_count",
            "status",
            "chapter_title",
        ],
    )
    print(df.to_string(index=False))


def save_scene_data_to_csv(
    metadata: list[dict[str, str | int]], book_dir: Path
) -> None:
    """
    Save the scene data to a CSV file.

    Args:
        metadata (list): A list of dictionaries containing scene metadata.
        output_file (Path): The path to the output CSV file.
    """
    if not metadata:
        print("No metadata found.")
        return
    output_file = book_dir / "notes" / "plotter.csv"
    if output_file.exists():
        overwrite = input(
            "CSV file already exists. Update now? This will overwrite all existing data: "
        )
        if overwrite.lower() != "y":
            print("Save operation cancelled.")
            return
    header = metadata[0].keys()
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerows(metadata)
    print(f"Scene data saved to {output_file}")


def get_book_dir() -> Path:
    """
    Get the path to the book directory.
    """
    book_options = [
        d.name for d in (Path(__file__).parents[1] / "books").iterdir() if d.is_dir()
    ]
    if len(book_options) == 1:
        book = book_options[0]
    elif len(book_options) == 0:
        print("No books found.")
        sys.exit(1)
    else:
        print("Available books:")
        for i, option in enumerate(book_options, start=1):
            print(f"{i}. {option}")
        book_choice = input(
            "Enter the number for the book you would like to view scene data for: "
        )
        book = book_options[int(book_choice) - 1]
    return Path(__file__).parents[1] / "books" / book


if __name__ == "__main__":
    book_dir = get_book_dir()
    scenes_dir = book_dir / "manuscript" / "scenes"
    metadata = load_scene_data(scenes_dir)
    print(f"Metadata found for {len(metadata)} scenes.")
    save = input("Save scene list to CSV? (y/n): ")
    if save.lower() == "y":
        save_scene_data_to_csv(metadata, book_dir)
    print("Scene list:")
    list_scene_data(metadata)
