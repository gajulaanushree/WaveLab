import matplotlib.pyplot as plt

from signals import generate_sine


t, y = generate_sine(
    amplitude=1,
    frequency=5,
    phase=0,
    duration=2,
    sampling_rate=1000
)

plt.figure(figsize=(12,6))

plt.plot(
    t,
    y,
    color="royalblue",
    linewidth=3,
    label="Sine Wave"
)

plt.title(
    "WaveLab v1.0",
    fontsize=18
)

plt.xlabel("Time (seconds)")

plt.ylabel("Amplitude")

plt.grid(True)

plt.legend()

plt.show()