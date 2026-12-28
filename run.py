"""Start QuizCraft.  Usage: python run.py [--demo] [--no-browser]"""
import socket
import sys
import threading
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent

if sys.version_info < (3, 10):
    sys.exit("QuizCraft needs Python 3.10 or newer. Install it from python.org and try again.")

sys.path.insert(0, str(ROOT / "vendor"))   # bundled libraries, so no internet is needed
sys.path.insert(0, str(ROOT))

from werkzeug.serving import make_server  # noqa: E402

from app import create_app  # noqa: E402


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
    demo = "--demo" in sys.argv
    app = create_app(ROOT / ("instance_demo" if demo else "instance"))
    if demo:
        from tools.demo_data import load
        load(app)
    port = free_port()
    url = f"http://127.0.0.1:{port}"
    server = make_server("127.0.0.1", port, app, threaded=True)
    print("\n  QuizCraft is running (offline, this computer only)")
    print(f"  Open:            {url}")
    print(f"  Instructor code: {app.config['INSTRUCTOR_CODE']}")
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
