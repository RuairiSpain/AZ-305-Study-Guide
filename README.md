# AZ-305 Study Guide

Study guide for Microsoft exam AZ-305, Designing Microsoft Azure Infrastructure Solutions.

**Read it online:** https://ruairispain.github.io/AZ-305-Study-Guide/

It follows the objectives in Microsoft's study guide (skills measured as of April 17, 2026). Check the
[official page](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305) before you book.

This is an unofficial revision guide, written with AI assistance. It is not affiliated with Microsoft.
Practice questions are original, not exam questions. Case studies are invented.
Check limits, SLAs and tier features on Microsoft Learn. Bicep and shell files have not been deployed.

## Layout

- `docs/`: the built website
- `labs/`: lab folders
- `content/`: guide text in Markdown
- `build.py`, `template.html`, `meta.py`, `site.json`, `trees.js`: the site generator

## Rebuild and publish

```bash
pip install markdown pygments
python3 build.py
git add -A && git commit -m "Update guide" && git push
git subtree push --prefix docs origin gh-pages
```
