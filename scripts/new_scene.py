import sys
from datetime import datetime
from pathlib import Path

SCENE_DIR = (
    f"{Path(__file__).resolve().parents[1]}/books/{sys.argv[1]}/manuscript/scenes"
)


def get_scene_details():
    header = {}
    header["scene_id"] = input(
        "Enter scene code (e.g., SOD-001; also used as the filename): "
    )
    header["scene_name"] = input("Enter scene name (e.g., The Beginning): ")
    header["scene_order"] = input(
        "Enter scene number (where in the story the scene falls; or enter to skip): "
    )
    header["word_count"] = input("Enter word count (default = 0): ")
    if not header["word_count"]:
        header["word_count"] = 0
    header["status"] = input(
        "Enter status (e.g., pending, writing, finished, aborted; default = pending): "
    )
    if not header["status"]:
        header["status"] = "pending"
    header["protagonist"] = input("Enter POV character for this scene (or enter to skip): ")
    header["chapter_title"] = input(
        "Enter chapter title for this scene (or enter to skip): "
    )
    header["created"] = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S%z")
    return header


def create_scene_file(scene_details):
    scene_file_path = f"{SCENE_DIR}/{scene_details['scene_id']}.md"
    with open(scene_file_path, "w") as f:
        f.write("---\n")
        f.write(f"scene_name: {scene_details['scene_name']}\n")
        f.write(f"scene_id: {scene_details['scene_id']}\n")
        f.write(f"scene_order: {scene_details['scene_order']}\n")
        f.write(f"word_count: {scene_details['word_count']}\n")
        f.write(f"status: {scene_details['status']}\n")
        f.write(f"protagonist: {scene_details['protagonist']}\n")
        f.write(f"chapter_title: {scene_details['chapter_title']}")
        f.write(f"created: {scene_details['created']}\n\n")
        f.write("---\n")
        f.write(f"# {scene_details['scene_name']}\n\n")
    print(f"Scene file created at: {scene_file_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: new_scene.py <novel_code>")
        sys.exit(1)

    novel_name = sys.argv[1]
    scene_details = get_scene_details()
    create_scene_file(scene_details)
