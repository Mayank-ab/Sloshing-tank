import numpy as np

# ----------------------------
# User parameters
# ----------------------------
A = 0.005        # meters (5 mm)
omega = 6.85     # rad/s
t_end = 9.0      # seconds (paper uses 9 s; change if you want)
dt = 0.001       # seconds (paper uses 0.001; you can use 0.0005, 0.01, etc.)

# Motion direction:
# Your mesh: x is thickness, y is tank width, z is height.
# So horizontal sloshing along y -> (0, y, 0)
move_in = "y"    # "x" or "y" or "z"

# Output file name (you will paste/move it later)
out_file = "motion.dat"


def disp(t: float) -> tuple[float, float, float]:
    """Return (dx, dy, dz) displacement at time t."""
    s = A * (1.0 - np.cos(omega * t))

    if move_in == "x":
        return (s, 0.0, 0.0)
    if move_in == "y":
        return (0.0, s, 0.0)
    if move_in == "z":
        return (0.0, 0.0, s)

    raise ValueError("move_in must be one of: 'x', 'y', 'z'")


# ----------------------------
# Generate time list
# ----------------------------
# include t_end (with small tolerance)
n_steps = int(np.floor(t_end / dt + 1e-12))
times = np.linspace(0.0, n_steps * dt, n_steps + 1)

# ----------------------------
# Write motion.dat (OpenFOAM tableFile format)
# ----------------------------
with open(out_file, "w") as f:
    f.write("(\n")
    for t in times:
        dx, dy, dz = disp(float(t))

        # IMPORTANT: format must be:
        # (time (dx dy dz) (rx ry rz))
        # rotation vector = (0 0 0) for pure translation
        f.write(
            f"({t:.6f} ({dx:.10f} {dy:.10f} {dz:.10f}) (0 0 0))\n"
        )
    f.write(")\n")

print("Wrote:", out_file)
print("First time:", times[0], "Last time:", times[-1], "N =", len(times))
