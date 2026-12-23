#!/usr/bin/env python3
"""Copies the notebooks from www.wirelessml.com and writes the list in README.md. Standard library only."""
import json, os, re, urllib.request

SITE = "https://www.wirelessml.com"
HERE = os.path.dirname(os.path.abspath(__file__))


def get(path):
    req = urllib.request.Request(f"{SITE}/{path}", headers={"User-Agent": "wirelessml-colab/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf8")


def readme(titles):
    rows = "\n".join(
        f"| [{t}]({SITE}/{s}) | [notebook]({s}.ipynb) | [Open in Colab](https://colab.research.google.com/github/garv08/wirelessml-colab/blob/main/{s}.ipynb) |"
        for s, t in sorted(titles.items(), key=lambda x: x[1].lower())
    )
    return f"""# WirelessML notebooks

Python code of selected tutorials on [www.wirelessml.com](https://www.wirelessml.com), one notebook per tutorial.
Read the tutorial for the maths and the explanations.

Run the cells from the top, because later cells use earlier ones. They need only NumPy, SciPy and Matplotlib,
which Colab already has. The notebooks show the method, and they are not tested products.

These files are copied from the website once a week (`update.py`), so please don't edit them here.
Found a mistake? Open an issue, or use "Suggest a correction" on the tutorial's page.

| Tutorial | File | Run |
|---|---|---|
{rows}

Code licence: MIT, see [LICENSE](LICENSE). The text of the tutorials is not covered by it.
"""


def main():
    titles = json.loads(get("notebooks/index.json"))
    if not titles or not all(re.fullmatch(r"[a-z0-9-]+", s) for s in titles):
        raise SystemExit("The list of notebooks looks wrong, so nothing was changed.")
    books = {s: get(f"notebooks/{s}.ipynb") for s in titles}
    for text in books.values():
        json.loads(text)
    for name in os.listdir(HERE):
        if name.endswith(".ipynb") and name[:-6] not in titles:
            os.remove(os.path.join(HERE, name))
    for slug, text in books.items():
        with open(os.path.join(HERE, slug + ".ipynb"), "w", encoding="utf8") as f:
            f.write(text)
    with open(os.path.join(HERE, "README.md"), "w", encoding="utf8") as f:
        f.write(readme(titles))


if __name__ == "__main__":
    main()
