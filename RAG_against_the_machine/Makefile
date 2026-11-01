#COLORS
GREEN = \033[1;92m
RED = \033[1;91m
YELLOW = \033[1;93m
RESET = \033[0m

NAME = RAG_against_the_machine

SRC	 	:= src

# Tools --------------------
UV 		:= uv
PY 		:= $(UV) run python
MYPY_FLAGS	:= --warn-return-any \
		   --warn-unused-ignores \
	           --ignore-missing-imports \
	           --disallow-untyped-defs \
	           --check-untyped-defs

ARGS		?=

.PHONY: help install run debug lint lint-strict clean fclean

# Commands --------------------

help:
	@echo "${YELLOW}Available Commands:${RESET}"
	@echo "${GREEN}  install      ->${RESET} Sync the virtual environment from uv.lock"
	@echo "${GREEN}  run          ->${RESET} Run the CLI (make run ARGS='index')"
	@echo "${GREEN}  debug        ->${RESET} Run the CLI with pdb (make debug ARGS='index')"
	@echo "${GREEN}  lint         ->${RESET} flake8 + mypy with required flags"
	@echo "${GREEN}  lint-strict  ->${RESET} flake8 + mypy --strict"
	@echo "${GREEN}  clean        ->${RESET} Remove caches and ignore files"

install:
	$(UV) sync
 
run:
	@echo "Running main program"
	@$(PY) -m $(SRC) $(ARGS)

debug:
	@echo "Running main program with debugger"
	@$(PY) -m pdb -m $(SRC) $(ARGS)

lint:
	@$(UV) run flake8 .
	@echo "flake8... ${GREEN}Success${RESET}"
	@$(UV) run mypy . $(MYPY_FLAGS)
	@echo "mypy... ${GREEN}Success${RESET}"

lint-strict:
	@$(UV) run flake8 .
	@echo "flake8... ${GREEN}Success${RESET}"
	@$(UV) run mypy . --strict
	@echo "mypy --strict... ${GREEN}Success${RESET}"

clean:
	@echo "$(RED)Removing cache files$(RESET)"
	@find . -path './.venv' -prune -o -type d -name '__pycache__' -print0 \
		| xargs -0 -r rm -rf
	@find . -path './.venv' -prune -o -type f -name '*.py[co]' -print0 \
		| xargs -0 -r rm -f
	@rm -rf .mypy_cache .pytest_cache .ruff_cache

fclean:
	@echo "$(RED)Removing virtual environment$(RESET)"
	@rm -rf .venv
