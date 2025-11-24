import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
from fitting_functions import *

data = np.loadtxt("tips.csv", delimiter=",", dtype=str)

bill_str = data[1:, 0]      
tip_str = data[1:, 1]       
pct_str = data[1:, 6]       

bill = bill_str.astype(np.float32)
tip = tip_str.astype(np.float32)
pct_tip = pct_str.astype(np.float32)

print("Bill = ", bill)
print("Tip = ", tip)
print("PctTip = ", pct_tip)


params, params_cov = scipy.optimize.curve_fit(linear, bill, tip)
slope = round(params[0], 2)
intercept = round(params[1], 2)

print_equation(slope, intercept, "dollars", "dollars")

# Equation of the line: y = 0.18 dollars/dollars + 0.17 dollars

plt.figure()
plt.scatter(bill, tip, label='Data')
plt.plot(bill, linear(slope, bill, intercept), label='Linear Fit')
plt.legend(loc='best')
plt.ylabel("Tip (dollars)")
plt.xlabel("Bill (dollars)")
plt.title("Tip vs Bill")
plt.show()


params2, params2_cov = scipy.optimize.curve_fit(linear, bill, pct_tip)
slope2 = round(params2[0], 2)
intercept2 = round(params2[1], 2)

print_equation(slope2, intercept2, "%", "dollars")

# Equation of the line: y = -0.02 %/dollars + 18.03 %

plt.figure()
plt.scatter(bill, pct_tip, label='Data')
plt.plot(bill, linear(slope2, bill, intercept2), label='Linear Fit')
plt.legend(loc='best')
plt.ylabel("PctTip (%)")
plt.xlabel("Bill (dollars)")
plt.title("Percent Tip vs Bill")
plt.show()
