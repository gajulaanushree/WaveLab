import numpy as np
from scipy import signal


def generate_sine(amplitude, frequency, phase, duration, sampling_rate):

    t = np.linspace(
        0,
        duration,
        int(duration * sampling_rate),
        endpoint=False
    )

    y = amplitude * np.sin(
        2 * np.pi * frequency * t + phase
    )

    return t, y