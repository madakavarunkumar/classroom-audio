
import subprocess
import socket
import webbrowser
import time
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent
MEDIAMTX_DIR = PROJECT_DIR.parent / "ClassroomAudio"

MEDIAMTX_EXE = MEDIAMTX_DIR / "mediamtx.exe"
CONFIG_FILE = MEDIAMTX_DIR / "mediamtx.yml"

HOST = "0.0.0.0"
PORT = 8000

def get_local_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("192.0.2.1", 80))
        return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        sock.close()

if not MEDIAMTX_EXE.exists():
    raise FileNotFoundError("MediaMTX application not found!")

if not CONFIG_FILE.exists():
    raise FileNotFoundError("MediaMTX configuration not found!")

print("Starting MediaMTX...")

mediamtx = subprocess.Popen(
    [str(MEDIAMTX_EXE), str(CONFIG_FILE)],
    cwd=str(MEDIAMTX_DIR)
)

time.sleep(2)

class ProjectHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_DIR), **kwargs)

server = ThreadingHTTPServer((HOST, PORT), ProjectHandler)

ip = get_local_ip()

print("\nCLASSROOM AUDIO IS READY")
print("Teacher: http://localhost:8000/teacher.html")
print(f"Students: http://{ip}:8000/student.html")
print("Keep this window open while using the system.")

webbrowser.open("http://localhost:8000/teacher.html")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nStopping Classroom Audio...")
finally:
    server.server_close()
    mediamtx.terminate()
    mediamtx.wait()
    print("Classroom Audio stopped.")
