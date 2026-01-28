import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# ================= LOGIN =================
def verificar_login():
    if user.get() == "admin" and pwd.get() == "1234":
        login.destroy()
        iniciar_app()
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")

# ================= APP PRINCIPAL =================
def iniciar_app():
    app = tk.Tk()
    app.title("Smart Travel Solutions S.R.L.")
    app.geometry("1000x600")
    app.configure(bg="#0f172a")

    # VARIABLES
    cliente = tk.StringVar()
    destino = tk.StringVar()
    transporte = tk.StringVar()
    hotel = tk.StringVar()
    dias = tk.IntVar(value=1)
    total = tk.DoubleVar(value=0)

    # FUNCIONES
    def calcular_presupuesto():
        precios_transporte = {
            "Avión": 3500,
            "Autobús": 1500,
            "Tren": 2200
        }

        precios_hotel = {
            "3 Estrellas": 2000,
            "4 Estrellas": 3500,
            "5 Estrellas": 5200
        }

        costo = 0
        costo += precios_transporte.get(transporte.get(), 0)
        costo += precios_hotel.get(hotel.get(), 0)
        costo += dias.get() * 900

        total.set(costo)
        barra["value"] = 100

        messagebox.showinfo(
            "Presupuesto",
            f"Total del viaje: RD${costo}"
        )

    def guardar_planilla():
        os.makedirs("data", exist_ok=True)
        with open("data/planillas.csv", "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                cliente.get(),
                destino.get(),
                transporte.get(),
                hotel.get(),
                dias.get(),
                total.get()
            ])
        messagebox.showinfo("Guardado", "Planilla guardada correctamente")

    # ================= MENÚ =================
    barra_menu = tk.Menu(app)

    menu_archivo = tk.Menu(barra_menu, tearoff=0)
    menu_archivo.add_command(label="Guardar planilla", command=guardar_planilla)
    menu_archivo.add_separator()
    menu_archivo.add_command(label="Salir", command=app.quit)

    menu_reportes = tk.Menu(barra_menu, tearoff=0)
    menu_reportes.add_command(label="Calcular presupuesto", command=calcular_presupuesto)

    barra_menu.add_cascade(label="Archivo", menu=menu_archivo)
    barra_menu.add_cascade(label="Reportes", menu=menu_reportes)

    app.config(menu=barra_menu)

    # ================= FORMULARIO =================
    frame = tk.Frame(app, bg="#020617", padx=30, pady=30)
    frame.pack(side="left", fill="y")

    def campo(texto, var, valores=None):
        tk.Label(
            frame,
            text=texto,
            fg="white",
            bg="#020617",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(10, 2))

        if valores:
            ttk.Combobox(
                frame,
                textvariable=var,
                values=valores,
                state="readonly"
            ).pack(fill="x")
        else:
            tk.Entry(
                frame,
                textvariable=var
            ).pack(fill="x")

    campo("Cliente", cliente)
    campo("Destino", destino, [
        "Río de Janeiro",
        "Montaña Mística",
        "Río Grande",
        "Guatapé Colombia",
        "Punta Cana"
    ])
    campo("Transporte", transporte, ["Avión", "Autobús", "Tren"])
    campo("Hotel", hotel, ["3 Estrellas", "4 Estrellas", "5 Estrellas"])

    tk.Label(
        frame,
        text="Días de viaje",
        fg="white",
        bg="#020617",
        font=("Segoe UI", 10, "bold")
    ).pack(anchor="w", pady=(10, 2))

    tk.Spinbox(frame, from_=1, to=30, textvariable=dias).pack(fill="x")

    tk.Button(
        frame,
        text="Calcular presupuesto",
        command=calcular_presupuesto,
        bg="#22c55e",
        font=("Segoe UI", 11, "bold")
    ).pack(pady=15, fill="x")

    tk.Button(
        frame,
        text="Guardar planilla",
        command=guardar_planilla,
        bg="#38bdf8",
        font=("Segoe UI", 11, "bold")
    ).pack(pady=5, fill="x")

    barra = ttk.Progressbar(frame, length=250)
    barra.pack(pady=10)

    # ================= PANEL DERECHO =================
    panel = tk.Frame(app, bg="#0f172a")
    panel.pack(expand=True, fill="both")

    tk.Label(
        panel,
        text="Sistema de Planilla de Viajes",
        font=("Segoe UI", 22, "bold"),
        fg="#facc15",
        bg="#0f172a"
    ).pack(pady=40)

    app.mainloop()

# ================= VENTANA LOGIN =================
login = tk.Tk()
login.title("Login - Smart Travel")
login.geometry("400x300")
login.configure(bg="#020617")

user = tk.StringVar()
pwd = tk.StringVar()

tk.Label(
    login,
    text="INICIO DE SESIÓN",
    fg="#38bdf8",
    bg="#020617",
    font=("Segoe UI", 16, "bold")
).pack(pady=20)

tk.Label(login, text="Usuario", fg="white", bg="#020617").pack()
tk.Entry(login, textvariable=user).pack(pady=5)

tk.Label(login, text="Contraseña", fg="white", bg="#020617").pack()
tk.Entry(login, textvariable=pwd, show="*").pack(pady=5)

tk.Button(
    login,
    text="INGRESAR",
    command=verificar_login,
    bg="#22c55e",
    font=("Segoe UI", 11, "bold")
).pack(pady=20)

login.mainloop()
