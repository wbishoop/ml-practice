import numpy as np
import matplotlib.pyplot as plt
x = np.array([50, 70, 90, 110, 130])
y = np.array([200, 280, 340, 420, 500])



plt.xlabel("Alan (m^2)")
plt.ylabel("Fiyat (1000 TL)")
plt.scatter(x, y)


def predict(x, w, b):
    return w*x+b

def cost_function(x, y, w, b):
    m = len(x)
    cost_sum = 0
    for i in range(0,m):
        cost_sum += (predict(x[i], w, b)-y[i])**2
    J = cost_sum/(2*m)
    return J


case_1=cost_function(x, y, 3, 50)
case_2=cost_function(x, y, 4, 0)
print(case_1, case_2)
plt.plot(x,predict(x, 3, 50))
plt.show()