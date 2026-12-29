"""Start QuizCraft.

    python run.py [--demo] [--no-browser]     start the app
    python run.py --backup                    save a copy of the database
    python run.py --restore                   bring back an earlier copy
"""
import socket
import sys
import threading
import webbrowser
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent

if sys.version_info < (3, 10):
    sys.exit("QuizCraft needs Python 3.10 or newer. Install it from python.org and try again.")

sys.path.insert(0, str(ROOT / "vendor"))   # bundled libraries, so no internet is needed
sys.path.insert(0, str(ROOT))

from werkzeug.serving import make_server  # noqa: E402

from app import create_app, db  # noqa: E402

DATA = ROOT / "database"
NAMES = ("quizcraft", "quizcraft_demo")


def _has_users(path):
    try:
        with closing(db.connect(path)) as con:
            return con.execute("SELECT count(*) FROM users").fetchone()[0] > 0
    except db.sqlite3.DatabaseError:
        return True   # never overwrite a file that cannot be read


def prepare_database(demo, root=ROOT):
    """Return the database to use, bringing over data from an older version the first time."""
    target = root / "database" / f"{NAMES[demo]}.db"
    old = root / ("instance_demo" if demo else "instance") / "quizcraft.db"
    template = root / "database" / "demo_template.db"
    if old.exists() and (not target.exists() or not _has_users(target)):
        db.copy_database(old, target)
        print(f"  Your earlier accounts and results were copied to database/{target.name}")
    elif demo and not target.exists() and template.exists():
        db.copy_database(template, target)
    return target


def make_backup():
    found = [DATA / f"{n}.db" for n in NAMES if (DATA / f"{n}.db").exists()]
    if not found:
        print("There is no database yet. Start the app once first.")
    for path in found:
        print(f"Saved: database/backups/{db.backup(path).name}")


def restore_backup():
    copies = sorted((DATA / "backups").glob("*.db"), key=lambda p: p.stat().st_mtime, reverse=True)[:20]
    if not copies:
        print("No backups were found in database/backups.")
        return
    print("Close the QuizCraft app window before restoring.\n")
    for i, path in enumerate(copies, 1):
        print(f"  {i}. {path.name}")
    choice = input("\nType the number to restore (or press Enter to cancel): ").strip()
    if not choice.isdigit() or not 1 <= int(choice) <= len(copies):
        print("Nothing was changed.")
        return
    source = copies[int(choice) - 1]
    name = source.name.split("--")[0]
    if name not in NAMES:
        print("This file name is not recognised. Nothing was changed.")
        return
    if input(f"Replace {name}.db with this backup? Type YES: ").strip() != "YES":
        print("Nothing was changed.")
        return
    try:
        db.restore(source, DATA / f"{name}.db")
    except ValueError as error:
        print(error)
        return
    print("Restored. The data you had before was also saved in database/backups.")


def free_port(start=8765):
    for port in range(start, start + 20):
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    sys.exit("No free port was found. Close other programs and try again.")


def main():
    if "--backup" in sys.argv:
        return make_backup()
    if "--restore" in sys.argv:
        return restore_backup()
    demo = "--demo" in sys.argv
    path = prepare_database(demo)
    app = create_app(ROOT / ("instance_demo" if demo else "instance"), database=path)
    if demo:
        from tools.demo_data import load
        load(app)
    port = free_port()
    url = f"http://127.0.0.1:{port}"
    server = make_server("127.0.0.1", port, app, threaded=True)
    print("\n  QuizCraft is running (offline, this computer only)")
    print(f"  Open:      {url}")
    print(f"  Database:  database/{path.name}")
    if demo:
        print("  Demo instructor: teacher@demo.local / Teach1234")
        print("  Demo student:    student@demo.local / Learn1234")
    print("  Keep this window open. Press Ctrl+C to stop.\n")
    if "--no-browser" not in sys.argv:
        threading.Timer(0.8, webbrowser.open, [url]).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()
