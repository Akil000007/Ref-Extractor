Sure — here is a **very simple, short, and clear README**, suitable for beginners and quick use.

---

# Reference Extractor (Simple README)

## What this script does

This Python script:

* Reads a **thesis discussion section**
* Finds **in-text citations** (author + year)
* Matches them with a **full reference list**
* Creates a new file containing **only the references cited in the discussion**

---

## Required files

Keep these files in the same folder:

* `discussion.txt` → Discussion section text
* `references.txt` → Full reference list (one reference per line)

---

## Output

* `extracted_refs.txt` → References cited in the discussion only

---

## How to run

1. Make sure Python is installed
2. Open a terminal in the folder
3. Run:

   ```bash
   python extract_references.py
   ```

---

## Supported citation styles

✔ `(Smith et al., 2020)`
✔ `Smith et al. (2020)`
✔ `(Smith, 2019; Rahman et al., 2021)`

---

## Notes

* Works for **author–year** styles (APA / Harvard)
* Does not support numbered citations `[1,2]`
* One reference per line in `references.txt`

---

## Result

Only the references **actually cited in the discussion** will appear in the output file.

---

If you want an **even shorter version** (2–3 lines) or a **commented header inside the code**, tell me.
