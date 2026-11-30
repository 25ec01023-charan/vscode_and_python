import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt

print("Python :", sys.version.split()[0])
print("numpy :", np._version__)
print("pandas :", pd._version__)
print("matplotlib:", matplotlib.__version__)

# A one-line smoke test of the plotting back-end
plt.plot([0, 1, 2, 3], [0, 1, 4, 9], marker="o")
plt.title("If you can see this window, the setup works")
plt.xlabel("x"); plt.ylabel("x squared")
plt.grid(True)
plt.show()
print("Hello1")
print("Hello2")
print("Hello4")
print("25EC01023")
print("20-12-2007")