import numpy as np
temps=[23,25,35,45,49]
nptemps=np.array(temps)
print("max temp:",np.max(temps))
print("min temp:",np.min(temps))
print("average:",np.mean(temps))
print("standard deviation:",np.std(temps))
print(temps)
print(np.where(nptemps>30,"hot","cool"))

