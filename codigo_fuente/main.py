import tkinter as tk
from tkinter import messagebox
from faker import Faker
import random

# Crear instancia de Faker
faker = Faker("es_MX")

# Diccionario de temas con funciones de Faker para generar palabras aleatorias según la categoría
temas = {
    "nombres": lambda: [faker.first_name([]) for _ in range(5)],
    "animales": lambda: random.sample(["perro", "gato", "tigre", "elefante", "león"], 5)
}

# Inicialización de variables globales
palabra_secreta = ""
letras_correctas = []
intentos = 0
max_intentos = 6
palabras_disponibles = []
tema_actual = ""

# Función que reinicia la selección de tema y la interfaz principal
def volver_a_elegir():
    canvas.delete("all")
    frame_juego.pack_forget()
    frame_tema.pack()

# Función que selecciona el tema y configura la palabra secreta
def seleccionar_tema(tema):
    global palabra_secreta, letras_correctas, intentos, palabras_disponibles, tema_actual
    letras_correctas = []
    intentos = 0
    tema_actual = tema
    palabras_disponibles = temas[tema]()  # Genera lista de palabras según el tema
    palabra_secreta = random.choice(palabras_disponibles).lower()

    # Preparar interfaz para el juego
    frame_tema.pack_forget()
    frame_juego.pack()
    actualizar_palabra_mostrada()
    actualizar_vidas()
    canvas.delete("all")
    print(f"Palabra secreta: {palabra_secreta}")  # Para depuración

# Dibuja una parte del ahorcado en el canvas según el número de intentos
def dibujar_ahorcado():
    partes = [
        lambda: canvas.create_oval(70, 20, 110, 60),        # Cabeza
        lambda: canvas.create_line(90, 60, 90, 120),        # Cuerpo
        lambda: canvas.create_line(90, 80, 60, 100),        # Brazo izquierdo
        lambda: canvas.create_line(90, 80, 120, 100),       # Brazo derecho
        lambda: canvas.create_line(90, 120, 70, 150),       # Pierna izquierda
        lambda: canvas.create_line(90, 120, 110, 150),      # Pierna derecha
    ]
    if intentos <= max_intentos and intentos > 0:
        partes[intentos - 1]()  # Dibuja solo la parte correspondiente al error actual

# Actualiza el texto que muestra la palabra con letras adivinadas y guiones
def actualizar_palabra_mostrada():
    mostrada = " ".join([letra if letra in letras_correctas else "_" for letra in palabra_secreta])
    palabra_label.config(text=mostrada)

# Actualiza el contador de vidas/errores
def actualizar_vidas():
    vidas_label.config(text=f"Errores: {intentos}/{max_intentos}")

# Función llamada al presionar Enter o hacer clic en "Intentar"
def intentar_adivinar(event=None):
    global intentos

    letra = entrada_letra.get().lower()
    entrada_letra.delete(0, tk.END)  # Limpia el campo de entrada

    if not letra.isalpha() or len(letra) != 1:
        messagebox.showwarning("Entrada inválida", "Ingresa solo una letra.")
        return

    if letra in letras_correctas or letra not in palabra_secreta and intentos >= max_intentos:
        return

    if letra in palabra_secreta:
        letras_correctas.append(letra)
        actualizar_palabra_mostrada()

        # Si se adivinaron todas las letras
        if all([l in letras_correctas for l in palabra_secreta]):
            messagebox.showinfo("¡Ganaste!", f"Adivinaste la palabra: {palabra_secreta}")
            volver_a_elegir()
    else:
        intentos += 1
        actualizar_vidas()
        dibujar_ahorcado()

        if intentos >= max_intentos:
            messagebox.showerror("¡Perdiste!", f"La palabra era: {palabra_secreta}")
            volver_a_elegir()

# -------------------- INTERFAZ --------------------

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Juego del Ahorcado")
ventana.geometry("500x400")
ventana.resizable(False, False)

# ------------ Frame: Selección de Tema ------------
frame_tema = tk.Frame(ventana)

titulo = tk.Label(frame_tema, text="Selecciona un tema", font=("Arial", 16))
titulo.pack(pady=10)

# Botones de selección por tema
for tema in temas:
    cantidad = len(temas[tema]())
    texto_boton = f"{tema.title()} ({cantidad} palabras)"
    tk.Button(frame_tema, text=texto_boton, width=25, command=lambda t=tema: seleccionar_tema(t)).pack(pady=5)

frame_tema.pack()

# ------------ Frame: Juego Principal ------------
frame_juego = tk.Frame(ventana)

palabra_label = tk.Label(frame_juego, text="", font=("Arial", 24))
palabra_label.pack(pady=20)

vidas_label = tk.Label(frame_juego, text="Errores: 0/6", font=("Arial", 14))
vidas_label.pack()

entrada_letra = tk.Entry(frame_juego, font=("Arial", 16), width=5, justify="center")
entrada_letra.pack(pady=10)
entrada_letra.bind("<Return>", intentar_adivinar)  # Permite usar la tecla Enter

btn_intentar = tk.Button(frame_juego, text="Intentar", command=intentar_adivinar)
btn_intentar.pack(pady=5)

btn_volver = tk.Button(frame_juego, text="Volver a elegir tema", command=volver_a_elegir)
btn_volver.pack(pady=10)

# Canvas para dibujo del personaje ahorcado
canvas = tk.Canvas(frame_juego, width=200, height=200, bg="white")
canvas.pack()

# Iniciar bucle de la ventana
ventana.mainloop()
