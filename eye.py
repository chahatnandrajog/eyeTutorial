import math as m
import random
import time

import numpy as np

SIZE = 8
FPS = 30
SS = 2
ASPECT = 1.40
MAXROWS = 30
TK_MS = 13.0

T_OPEN = 0.9
T_OPEN_D = 2.4
T_BLINK = 4.0
T_Z0 = 5.4
T_ZD = 28.0
ZEND = 14.0
T_SPACE = T_Z0 + T_ZD
T_HEART = T_Z0 + 3.5
T_HEART_D = 26.0

WO = 0.78
HU, HL = 0.30, 0.20
RI = 0.27
RP0 = 0.098
GS0 = 0.085
GS_MAX = 1.5

RAMP = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
NR = len(RAMP) - 1
CIDX = {c: i for i, c in enumerate(RAMP)}
QL = 24

rng = np.random.RandomState(5)
prnd = random.Random(9)