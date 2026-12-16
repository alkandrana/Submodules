# ============================================
#  Makefile — Writing Project Utilities
#  For: Markdown .md manuscript workflow (each scene is a separate .md file)
#  With: Scene tracking via scenes.csv
# ============================================

# ---- CONFIGURATION ----

MANUSCRIPT = novels/manuscript/
SCENES     = novels/logs/scene-log.csv
CHAR 			 = characters.csv
LOG        = logs/writing-log.csv

# ---- BASIC UTILITIES ----

# Show all available commands
help:
	@echo "Available commands:"
	@echo "  make list-scenes             # Pretty-print scenes table"
	@echo "  make scene-name id=SCENE     # Get scene title"
	@echo "  make scene-wc id=SCENE       # Get scene wordcount"
	@echo ""
	@echo "  make wc-scenes               # Total wordcount from scenes.csv"
	@echo ""
	@echo "  make open                    # Open manuscript files for editing"
	@echo "  make backup                  # Zip the entire repo"
	@echo ""


# ---- SCENE UTILITIES ----

# Pretty table view of the scenes
list-scenes:
	@column -s, -t < $(SCENES)

update-scenes:
	@python scripts/list_scenes.py

# Lookup scene name by ID
scene-name:
	@awk -F, -v id="$(id)" 'NR>1 && $$1==id { print $$2; exit }' $(SCENES)

# Lookup scene wordcount
scene-wc:
	@awk -F, -v id="$(id)" 'NR>1 && $$1==id { print $$4; exit }' $(SCENES)

# Total of all scene wordcounts
wc-scenes:
	@awk -F, 'NR>1 { total += $$4 } END { print total }' $(SCENES)

# List all scene IDs
scene-ids:
	@python scripts/list_ids.py "$(book)"


# ---- MANUSCRIPT UTILITIES ----

# Open manuscript files for editing
open:
	@nvim "$(MANUSCRIPT)" >/dev/null 2>&1 &

# ---- CREATION UTILITIES ----

#  Create a new novel
new-novel:
	@python3 scripts/new_novel.py "$(book)"

# Creat a new scene
new-scene:
	@python3 scripts/new_scene.py "$(book)"

# ---- WORLDBUILDING ----

char-list:
	@echo "Character List:"
	@column -s,t "$(CHAR)"

# ---- BACKUP ----

# Create a timestamped zip of the entire repository
backup:
	@name=$$(date +%Y-%m-%d-%H%M)_backup.zip; \
	echo "Creating $$name..."; \
	zip -r "$$name" . >/dev/null; \
	echo "Done."


