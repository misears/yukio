import os
import sys
from pathlib import Path


if sys.version_info < (3, 10):
    raise RuntimeError(
        f"Yukio requires Python 3.10 or newer. Detected: {sys.version.split()[0]}"
    )

from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDialog,
    QLabel,
    QMainWindow,
    QPushButton,
    QStatusBar,
    QVBoxLayout,
    QWidget,
)

from memory_store import load_memory, save_memory
from narrator import Narrator
from permission import PermissionPreset, PermissionState
from plan import Plan
from presence import PresenceIndicator


APPDATA = Path(os.environ["APPDATA"]) / "Yukio"
FIRST_RUN_FLAG = APPDATA / "config" / "first_run_complete"


def is_first_run() -> bool:
    return not FIRST_RUN_FLAG.exists()


class FirstRunWizard(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Welcome to Yukio")
        layout = QVBoxLayout()

        layout.addWidget(
            QLabel("Hi, I'm Yukio.\nI run completely offline and only remember what you allow.")
        )

        layout.addWidget(QLabel("Choose a permission preset:"))
        self.preset_box = QComboBox()
        self.preset_box.addItems(["Studio", "Safe", "Power"])
        layout.addWidget(self.preset_box)

        finish_btn = QPushButton("Finish setup")
        finish_btn.clicked.connect(self.finish)
        layout.addWidget(finish_btn)

        self.setLayout(layout)

    def finish(self):
        mem = load_memory()
        mem["preferences"]["default_permission_preset"] = self.preset_box.currentText()
        save_memory(mem)

        FIRST_RUN_FLAG.parent.mkdir(parents=True, exist_ok=True)
        FIRST_RUN_FLAG.write_text("done", encoding="utf-8")
        self.accept()


class YukioWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Yukio")

        self.memory = load_memory()
        preset_name = self.memory["preferences"].get("default_permission_preset", "Studio")
        self.permission_preset = PermissionPreset(preset_name)
        self.permission_state = PermissionState.OBSERVE
        self.presence_state = "IDLE"

        self.status = QStatusBar()
        self.setStatusBar(self.status)

        self.presence_indicator = PresenceIndicator("● IDLE")
        self.status.addPermanentWidget(self.presence_indicator)

        main_label = QLabel("Yukio is ready.")
        self.output = QLabel("")

        self.preset_box = QComboBox()
        self.preset_box.addItems(["Studio", "Safe", "Power"])
        self.preset_box.setCurrentText(self.permission_preset.value)
        self.preset_box.currentTextChanged.connect(self.change_preset)

        speak_btn = QPushButton("Say hello")
        speak_btn.clicked.connect(self.say_hello)

        memory_btn = QPushButton("Show memory file location")
        memory_btn.clicked.connect(self.show_memory_info)

        layout = QVBoxLayout()
        layout.addWidget(main_label)
        layout.addWidget(self.output)
        layout.addWidget(QLabel("Permission preset:"))
        layout.addWidget(self.preset_box)
        layout.addWidget(speak_btn)
        layout.addWidget(memory_btn)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.narrator = Narrator(self.display_text)
        self.update_status()

    def set_presence(self, state: str):
        self.presence_state = state
        self.presence_indicator.set_presence(state)
        self.update_status()

    def update_status(self):
        self.status.showMessage(
            f"Preset: {self.permission_preset.value} | "
            f"Permission: {self.permission_state.value} | "
            f"Presence: {self.presence_state} | "
            f"Data: {APPDATA}"
        )

    def display_text(self, text: str):
        self.output.setText(text)

    def change_preset(self, value: str):
        self.permission_preset = PermissionPreset(value)
        self.memory["preferences"]["default_permission_preset"] = value
        save_memory(self.memory)
        self.update_status()
        self.narrator.deliver(
            Plan(
                text=f"Permission preset set to {value}.",
                speak=True,
                emotion="neutral",
            )
        )

    def say_hello(self):
        self.set_presence("ACTIVE")
        self.narrator.deliver(
            Plan(
                text="Hello. I am Yukio, your offline companion.",
                speak=True,
                emotion="warm",
            )
        )

    def show_memory_info(self):
        self.display_text(f"Memory file is at: {APPDATA / 'memory' / 'yukio_memory.json'}")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    if is_first_run():
        wizard = FirstRunWizard()
        wizard.exec()

    win = YukioWindow()
    win.resize(600, 400)
    win.show()
    sys.exit(app.exec())
