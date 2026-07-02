from enum import Enum


class PermissionPreset(Enum):
    STUDIO = "Studio"
    SAFE = "Safe"
    POWER = "Power"


class PermissionState(Enum):
    OBSERVE = "Observe"
    SUGGEST = "Suggest"
    ACT = "Act"
    SENSITIVE = "Sensitive"
