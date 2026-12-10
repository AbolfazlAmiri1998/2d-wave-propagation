
import sys
import numpy as np
import matplotlib

print("=" * 45)
print("2D WAVE PROPAGATION PROJECT")
print("=" * 45)

print(f"Python version: {sys.version.split()[0]}")
print(f"NumPy version: {np.__version__}")
print(f"Matplotlib version: {matplotlib.__version__}")

# A simple numerical calculation
a = np.array([1, 2, 3, 4, 5])
print(f"\nNumPy array: {a}")
print(f"Array mean: {np.mean(a)}")
print(f"Array sum: {np.sum(a)}")

print("\nEnvironment check completed successfully!")