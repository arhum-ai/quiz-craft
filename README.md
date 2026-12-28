# QuizCraft: offline quiz generator for lecture notes

Instructors upload PDF, DOCX or TXT notes (or paste text). QuizCraft finds topics, writes
questions from the notes, and marks student attempts. Python + Flask + SQLite. No internet needed.

## Run it
**Windows (64-bit):** you do not need to install Python. If none is found, the start file downloads a portable
copy from python.org into the `python/` folder. This needs internet **once**; afterwards the app is fully offline.
**Mac / Linux:** Python 3.10 or newer is needed. All other libraries are bundled in `vendor/`.

| | Normal | With demo data |
|---|---|---|
| Windows | double-click `Start_QuizCraft.bat` | double-click `Start_Demo.bat` |
| Mac / Linux | `sh start.sh` | `sh start.sh --demo` |

The browser opens at http://127.0.0.1:8765 (or the next free port, shown in the window).
`OPEN_APP.html` is a clickable page with the same link. The app must be started first.

**Instructor sign-up code:** printed in the app window (saved in `instance/instructor_code.txt`).

**Demo accounts** (demo mode only): `teacher@demo.local` / `Teach1234`, `student@demo.local` / `Learn1234`.

## Features
- Uploads up to 50 MB; quizzes of up to 1000 questions
- Student practice area: private files and quizzes with unlimited attempts
- Instructor and Student roles, protected pages, PBKDF2 password hashing, CSRF protection
- PDF / DOCX / TXT / pasted text, with clear errors for empty, scanned, damaged or unsupported files
- Topic detection from headings, key-term extraction
- Question types: term and definition, fill in the blank, correct statement, True/False
- Easy, medium, hard and mixed; topic selection; 1 to 1000 questions
- New quizzes avoid earlier questions; each attempt shuffles questions and options
- Instructor review and editing before publishing; publish to all or selected students
- Timer, autosave, progress, automatic scoring, explanations, history, class results

## How questions are generated (and limits)
This is **rule-based NLP, not a large language model**, which is why it works offline.
Each question is built from one sentence of the notes and stores it as evidence.
- Best with clear definition sentences ("A router is a device that ...") under headings. English only.
- Easy = recall a definition; medium = fill a gap; hard = separate a true statement from mixed-up ones.
  These are design levels, not measured difficulty.
- Wrong options are other terms from the same notes. Now and then one may be weak or arguably right,
  so **always review a draft before publishing**.
- A file can only give as many different questions as its text supports. Very large quizzes reuse sentences
  with a different blank or question type, and their quality is lower.
- Up to 5 million characters of text are read from one file.
- Short material gives only a limited number of different questions; the app says when it runs out.
- Scanned PDFs need OCR first. In DOCX files, text inside headers, footnotes or images is not read.
- The app serves this computer only. Students take quizzes on the same computer with their own login.
  Using several computers would need a hosted, HTTPS-protected server.

## Project layout
`app/` (code, templates, style) · `tests/` · `sample_data/` · `tools/` · `docs/` · `vendor/` (libraries)

## Tests
    python -S -m unittest discover -s tests

## Data
See [docs/DATASET.md](docs/DATASET.md). Your data is stored in `instance/` and is not committed to Git.

## Publish to GitHub and submit
1. Put your own name on the existing commits:

       git config user.name "Your Name"
       git config user.email "you@example.com"
       git rebase -r --root --exec "git commit --amend --no-edit --reset-author"

2. On github.com create a new **empty** repository called `QuizCraft` (no README).
3. Push:

       git remote add origin https://github.com/YOUR-USERNAME/QuizCraft.git
       git push -u origin main

4. In the repository open **Settings > Collaborators > Add people**, enter `malaikarajpoot523@gmail.com`
   and send the invitation.
5. Submit the repository URL and a screenshot showing the pending invitation.

## Credits
Built with Flask, Werkzeug, Jinja, Click, pypdf and related libraries (licences in `vendor/`).
Developed with help from an AI assistant (Claude).
