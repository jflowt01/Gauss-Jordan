import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def gauss_jordan(A):
    A = A.astype(float)
    n = len(A)

    for k in range(n):
        A[k] = A[k] / A[k][k]
        for i in range(n):
            if i != k:
                A[i] = A[i] - A[i][k] * A[k]

    return A

def resolver():
    try:
        n = int(entry_n.get())
        datos = entrada_texto.get("1.0", tk.END).strip().split()

        if len(datos) != n * (n + 1):
            messagebox.showerror("Error", "Cantidad de datos incorrecta")
            return

        A = np.array(list(map(float, datos))).reshape(n, n + 1)
        R = gauss_jordan(A.copy())
        soluciones = R[:, -1]

        salida.set(str(soluciones))

        graficar(A, soluciones)

    except:
        messagebox.showerror("Error", "Datos inválidos")

def graficar(A, soluciones):
    n = len(A)

    if n == 2:
        x = np.linspace(-10, 10, 200)

        a1, b1, c1 = A[0]
        a2, b2, c2 = A[1]

        y1 = (c1 - a1 * x) / b1
        y2 = (c2 - a2 * x) / b2

        plt.figure()
        plt.plot(x, y1)
        plt.plot(x, y2)
        plt.scatter(soluciones[0], soluciones[1])
        plt.title("Sistema 2D")
        plt.show()

    elif n == 3:
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        x = np.linspace(-10, 10, 10)
        y = np.linspace(-10, 10, 10)
        X, Y = np.meshgrid(x, y)

        for ecuacion in A:
            a, b, c, d = ecuacion
            Z = (d - a * X - b * Y) / c
            ax.plot_surface(X, Y, Z, alpha=0.5)

        ax.scatter(soluciones[0], soluciones[1], soluciones[2])
        ax.set_title("Sistema 3D")
        plt.show()

    else:
        plt.figure()
        plt.imshow(A, aspect='auto')
        plt.colorbar()
        plt.title("Mapa de calor de la matriz")
        plt.show()

ventana = tk.Tk()
ventana.title("Gauss-Jordan")

tk.Label(ventana, text="Numero de variables").pack()

entry_n = tk.Entry(ventana)
entry_n.pack()

tk.Label(ventana, text="Matriz aumentada").pack()

entrada_texto = tk.Text(ventana, height=10, width=40)
entrada_texto.pack()

tk.Button(ventana, text="Resolver", command=resolver).pack()

salida = tk.StringVar()
tk.Label(ventana, textvariable=salida).pack()

ventana.mainloop()
