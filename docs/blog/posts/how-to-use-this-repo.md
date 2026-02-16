---
date: 2026-02-16
tags:
  - meta
  - workflow
---

# How to Effectively Use This Repo

## Question

What's the workflow for using this research notebook, and how do I set it up on a new machine?

<!-- more -->

## Experiment

### Day-to-day workflow

1. **Run your experiment** in whatever environment it needs (pixi, conda, throwaway venv, etc.) — the site never runs experiment code.
2. **Save outputs** (figures, tables, exported notebooks) into your post's directory.
3. **Create a new post:**
   ```bash
   .venv/bin/python scripts/new_experiment.py "My Experiment Title" --tag mytag
   ```
4. **Write up the markdown** following the template: Question → Experiment → What I Learned → References.
5. **Preview locally:**
   ```bash
   .venv/bin/mkdocs serve
   ```
6. **Deploy:**
   ```bash
   git add docs/blog/posts/my-experiment-title.md
   git commit -m "Add experiment: my experiment title"
   .venv/bin/mkdocs gh-deploy
   git push
   ```

### Setting up on a new machine

The repo is just markdown and config — no experiment code runs inside it. To get it working on a new machine:

```bash
git clone git@github.com:Rajeeva-IITM/research-notebook.git
cd research-notebook
python3 -m venv .venv
.venv/bin/pip install mkdocs-material
```

That's it for local use (`mkdocs serve`, `mkdocs build`).

To deploy to GitHub Pages from the new machine, you'll need to set up GitHub authentication (e.g., generate a new SSH key and add it to your GitHub account). The SSH key on the old machine is not part of the repo — it's just that machine's credential.

## What I Learned

- The site and experiments are fully decoupled: experiments run anywhere, the site is just static markdown.
- The `.venv/` is not committed — recreate it with `pip install mkdocs-material` on any new machine.
- SSH keys are per-machine, not per-repo. Moving to a new system just means setting up auth again.
- `mkdocs gh-deploy` pushes a built `gh-pages` branch; `git push` pushes the source files on `master`. Both are needed.

## References

- [mkdocs-material getting started](https://squidfunk.github.io/mkdocs-material/getting-started/)
- [mkdocs gh-deploy docs](https://www.mkdocs.org/user-guide/deploying-your-docs/)
