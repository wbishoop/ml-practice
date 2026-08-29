import numpy as np
import matplotlib.pyplot as plt

# Veri - günlük çalışma saati ve sınav puanı
x = np.array([1, 2, 3, 4, 5, 6, 7, 8])
y = np.array([30, 45, 50, 65, 70, 80, 85, 95])

# Görev:
# 1. compute_cost(x, y, w, b) yaz
# 2. compute_gradient(x, y, w, b) yaz  
# 3. gradient_descent(x, y, w, b, alpha, num_iters) yaz
# 4. alpha=0.01, num_iters=1000 ile çalıştır
# 5. Sonuç doğrusunu scatter plot üstüne çiz

def compute_cost(x, y, w, b):
    m=x.shape[0]
    cost=0
    for i in range(0,m):
        cost += ((w*x[i]+b)-y[i])**2
    cost /= (2*m) 
    return cost

def compute_gradient(x, y, w, b):
    m=x.shape[0]
    dj_dw=0
    dj_db=0
    for i in range(m):
        dj_dw+=(w*x[i]+b-y[i])*x[i]
        dj_db+=(w*x[i]+b-y[i])
    dj_dw /= m
    dj_db /= m
    return dj_dw, dj_db

def gradient_descent(x, y, w_in, b_in, alpha, num_iters):
    w=w_in
    b=b_in
    for i in range(num_iters):
        dj_dw, dj_db=compute_gradient(x,y,w,b)
        w-=alpha*dj_dw
        b-=alpha*dj_db
    return w,b

def predict(x,w,b):
    return w*x+b

alpha=0.01
num_iters=10000
w_in=0
b_in=0
w_final, b_final = gradient_descent(x,y,w_in,b_in,alpha,num_iters)
J_init=compute_cost(x,y,0,0)
J_final=compute_cost(x,y,w_final,b_final)
print(w_final, b_final)
print(J_init, J_final)
plt.scatter(x,y)
plt.plot(x,predict(x,w_final,b_final))
plt.show()
