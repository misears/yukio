import time
import subprocess
from pywinauto.application import Application

exe = r"c:\Users\misea\OneDrive\Documents\AI Project Folders\yukio\dist\Yukio\Yukio.exe"
proc = subprocess.Popen([exe])
app = Application(backend="uia").connect(process=proc.pid, timeout=20)

def wait_window(title, timeout=20):
    end = time.time() + timeout
    while time.time() < end:
        for w in app.windows():
            try:
                if w.window_text() == title and w.is_visible():
                    return w
            except Exception:
                continue
        time.sleep(0.3)
    return None

wizard = wait_window("Welcome to Yukio", timeout=8)
if wizard is not None:
    for b in wizard.descendants(control_type="Button"):
        if b.window_text().strip().lower() == "finish setup":
            b.click_input()
            time.sleep(1)
            break

main = wait_window("Yukio", timeout=20)
if main is None:
    titles = [w.window_text() for w in app.windows()]
    raise RuntimeError(f"Yukio main window not found. Seen: {titles}")

buttons = main.descendants(control_type="Button")
print("BUTTONS", [b.window_text() for b in buttons])

clicked = False
for b in buttons:
    if b.window_text().strip().lower() == "say hello":
        b.click_input()
        clicked = True
        break
print("SAY_HELLO_CLICKED", clicked)

time.sleep(2)
texts = [t.window_text() for t in main.descendants(control_type="Text")]
match = [t for t in texts if "Hello. I am Yukio, your offline companion." in t]
print("OUTPUT_UPDATED", bool(match))
if match:
    print("OUTPUT_TEXT", match[0])

main.close()
time.sleep(1)
if proc.poll() is None:
    proc.terminate()
