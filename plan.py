from dataclasses import dataclass


@dataclass
class Plan:
    text: str
    speak: bool
    emotion: str
