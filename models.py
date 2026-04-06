from dataclasses import dataclass
from enum import Enum

class Axis(Enum):
    X = 'x'
    Y = 'y'
    Z = 'z'

class Change(Enum):
    UP = 'up'
    DOWN = 'down'
    NONE = 'none'

class Motion(Enum):
    NOSE_DOWN = 'nose_down'
    ROLL_RIGHT = 'roll_right'
    UPSIDE_DOWN = 'upside_down'

@dataclass(frozen=True)
class Observation:
    motion: Motion
    x_change: Change
    y_change: Change
    z_change: Change
    
@dataclass(frozen=True)
class OrientationCandidate:
    body_x_source: Axis
    body_x_sign: int
    body_y_source: Axis
    body_y_sign: int
    body_z_source: Axis
    body_z_sign: int