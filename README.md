# Research Notebook

Personal site for documenting micro-experiments. Each post follows: Question → Experiment → What I Learned → References.

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install mkdocs-material
```

## Usage

```bash
# Serve locally
.venv/bin/mkdocs serve

# New experiment post
.venv/bin/python scripts/new_experiment.py "My Title" --tag mytag

# Build static site
.venv/bin/mkdocs build

# Deploy to GitHub Pages
.venv/bin/mkdocs gh-deploy
```
