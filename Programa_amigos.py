import os
import tkinter as tk
from tkinter import messagebox


def volver():
    ventana.destroy()
    root.deiconify()


def principal():
    global ventana

    ventana = tk.Toplevel()
    ventana.title("Opciones")
    ventana.geometry("200x250")
    ventana.maxsize(200,250)
    ventana.minsize(200,250)

    tk.Button(
        ventana,
        font="Arial 17",
        text="Añadir amigo",
        command=add_friend
    ).place(x=100, rely=0.1, anchor="center")

    tk.Button(
        ventana,
        font="Arial 17",
        text="Volver",
        command=volver
    ).place(x=100, rely=0.9, anchor="center")

    root.withdraw()


def add_friend():
    nuevo_nombre = entrada1.get()
    nuevo_numero = entrada2.get()

    if nuevo_nombre == "" or nuevo_numero == "":
        messagebox.showerror("Error", "Llene todos los campos.")
        return

    try:
        nuevo_numero = int(nuevo_numero)
    except ValueError:
        messagebox.showerror("Error", "El número debe ser entero.")
        return

    file_name = "friendsContact.txt"

    if not os.path.exists(file_name):
        open(file_name, "w").close()

    found = False

    with open(file_name, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            nombre, numero = line.split("|")
            numero = int(numero)

            if nombre == nuevo_nombre or numero == nuevo_numero:
                found = True
                break

    if not found:
        with open(file_name, "a") as file:
            file.write(f"{nuevo_nombre} | {nuevo_numero}\n")

        entrada1.delete(0, tk.END)
        entrada2.delete(0, tk.END)

        respuesta = messagebox.askyesno(
            "Éxito",
            "Amigo añadido con éxito.\n\n¿Desea volver para agregar otro contacto?"
        )

        if respuesta:
            volver()

    else:
        messagebox.showerror("Error", "El número o nombre ya existe.")


root = tk.Tk()
root.title("Portal de contactos")
root.geometry("400x200")
root.maxsize(400,200)
root.minsize(400,200)

tk.Label(root, font="Arial 17", text="Nombre del contacto: ").place(y=25)
tk.Label(root, font="Arial 17", text="Numero del contacto: ").place(y=75)

tk.Button(
    root,
    font="Arial 17",
    text="Entrar",
    command=principal
).place(y=125, x=170)

entrada1 = tk.Entry(root)
entrada2 = tk.Entry(root)

entrada1.place(y=25, x=220)
entrada2.place(y=75, x=220)

root.mainloop()