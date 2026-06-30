VENV_DIR = venv
PYTHON = $(VENV_DIR)/bin/python3.13
PIP = $(VENV_DIR)/bin/pip
PDB = $(VENV_DIR)/bin/python3.13 -m pdb
FLAKE8 = $(VENV_DIR)/bin/flake8
MYPY = $(VENV_DIR)/bin/mypy
PREFIX = src

FILE ?= config.txt

PY_FILES = a_maze_ing.py \
           $(PREFIX)/core/models.py \
           $(PREFIX)/algorithms/build.py \
           $(PREFIX)/algorithms/solve.py \
           $(PREFIX)/ui/render.py \
           $(PREFIX)/ui/play.py \
           $(PREFIX)/io/parser.py \
           $(PREFIX)/io/exporter.py

all: install

install: $(VENV_DIR)/bin/activate

$(VENV_DIR)/bin/activate:
	python3.13 -m venv $(VENV_DIR)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	touch $(VENV_DIR)/bin/activate

run: install
	PYTHONPATH=src $(PYTHON) a_maze_ing.py $(FILE)

debug: install
	$(PDB) a_maze_ing.py $(FILE)

lint: install
	$(FLAKE8) $(PY_FILES)
	$(MYPY) $(PY_FILES) --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name ".mypy_cache" -exec rm -rf {} +

fclean: clean
	rm -rf $(VENV_DIR)

re: fclean all

.PHONY: all install run debug clean fclean re lint lint-strict
