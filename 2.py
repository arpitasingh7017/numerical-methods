import numpy as np
import matplotlib.pyplot as plt




x_points = np.array([-5.0, -4.473684210526316, -3.947368421052632, -3.4210526315789473,
    -2.8947368421052633, -2.368421052631579, -1.8421052631578947, -1.3157894736842106,
    -0.7894736842105265, -0.2631578947368425, 0.2631578947368416, 0.7894736842105257,
    1.3157894736842106, 1.8421052631578947, 2.3684210526315788, 2.894736842105263,
    3.421052631578947, 3.947368421052632, 4.473684210526315, 5.0])

y_points = np.array([256.0, -184.54497740195367, -127.96092724887012, -84.49832337075375,
    -52.407639597608984, -29.93934975944016, -15.34392768625164, -6.8718472080478215,
    -2.773582154833067, -1.2996063566117515, -0.7003936433882497, 0.7735821548330629,
    4.8718472080478215, 13.34392768625164, 27.939349759440145, 50.40763959760896,
    82.49832337075372, 125.96092724887012, 182.54497740195353, 254.0])




def lagrange_basis(x, j, x_points):
    L = 1
    for m in range(len(x_points)):
        if m != j:
            L *= (x - x_points[m]) / (x_points[j] - x_points[m])
    return L




def lagrange_interpolation(x, x_points, y_points):
    y = 0
    for j in range(len(x_points)):
        y += y_points[j] * lagrange_basis(x, j, x_points)
    return y




x_vals = np.linspace(0, 3, 200)
y_vals = [lagrange_interpolation(x, x_points, y_points) for x in x_vals]




plt.figure(figsize=(6,4))
plt.plot(x_vals, y_vals, 'g-', label="Lagrange Interpolation")
plt.scatter(x_points, y_points, color='red', label="Data Points")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Lagrange Interpolation Example")
plt.legend()
plt.grid(True)
plt.show()