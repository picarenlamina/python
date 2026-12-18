import tkinter as tk
from tkinter import messagebox


# ==========================================
# 1. MODELO (Lógica de conversión)
# ==========================================
class ConversorModel:

  def celsius_a_fahrenheit(self, celsius: float) -> float:
    """Convierte grados Celsius a Fahrenheit."""
    return (celsius * 9 / 5) + 32

  def fahrenheit_a_celsius(self, fahrenheit: float) -> float:
    """Convierte grados Fahrenheit a Celsius."""
    return (fahrenheit - 32) * 5 / 9


# ==========================================
# 2. VISTA (Interfaz gráfica con Tkinter)
# ==========================================
class ConversorView(tk.Tk):

  def __init__(self):
    super().__init__()
    self.title("Conversor °C ↔ °F (MVC)")
    self.geometry("320x270")
    self.resizable(False, False)

    self.controller = None
    self._crear_widgets()

  def _crear_widgets(self):
    """Configura y posiciona los elementos visuales."""
    # Entrada
    self.lbl_entrada = tk.Label(
        self, text="Grados Celsius (°C):", font=("Arial", 10)
    )
    self.lbl_entrada.pack(pady=(15, 2))
    self.entry_entrada = tk.Entry(self, justify="center", font=("Arial", 11))
    self.entry_entrada.pack(pady=2)

    # Frame para agrupar los botones en horizontal
    frame_botones = tk.Frame(self)
    frame_botones.pack(pady=15)

    self.btn_convertir = tk.Button(
        frame_botones,
        text="Convertir a °F",
        bg="#2196F3",
        fg="white",
        width=14,
    )
    self.btn_convertir.pack(side=tk.LEFT, padx=5)

    self.btn_invertir = tk.Button(
        frame_botones,
        text="⇅ Invertir",
        bg="#FF9800",
        fg="white",
        width=10,
    )
    self.btn_invertir.pack(side=tk.LEFT, padx=5)

    # Salida (Solo lectura)
    self.lbl_salida = tk.Label(
        self, text="Grados Fahrenheit (°F):", font=("Arial", 10, "bold")
    )
    self.lbl_salida.pack(pady=(5, 2))
    self.entry_salida = tk.Entry(
        self, justify="center", state="readonly", font=("Arial", 11, "bold")
    )
    self.entry_salida.pack(pady=2)

  def set_controller(self, controller):
    """Conecta los botones de la vista con el controlador."""
    self.controller = controller
    self.btn_convertir.config(command=self.controller.manejar_conversion)
    self.btn_invertir.config(command=self.controller.invertir_modo)

  def obtener_valor_entrada(self) -> str:
    """Devuelve el texto introducido por el usuario."""
    return self.entry_entrada.get()

  def mostrar_resultado(self, valor: float, unidad: str):
    """Muestra el resultado en el textbox de solo lectura."""
    self.entry_salida.config(state="normal")
    self.entry_salida.delete(0, tk.END)
    self.entry_salida.insert(0, f"{valor:.2f} {unidad}")
    self.entry_salida.config(state="readonly")

  def limpiar_salida(self):
    """Vacía el textbox de resultado."""
    self.entry_salida.config(state="normal")
    self.entry_salida.delete(0, tk.END)
    self.entry_salida.config(state="readonly")

  def actualizar_etiquetas(
      self, texto_entrada: str, texto_salida: str, texto_boton: str
  ):
    """Cambia los textos de la interfaz según el modo de conversión."""
    self.lbl_entrada.config(text=texto_entrada)
    self.lbl_salida.config(text=texto_salida)
    self.btn_convertir.config(text=texto_boton)

  def mostrar_error(self, mensaje: str):
    """Muestra una alerta si la entrada no es válida."""
    messagebox.showerror("Error de entrada", mensaje)


# ==========================================
# 3. CONTROLADOR (Intermediario)
# ==========================================
class ConversorController:

  def __init__(self, model: ConversorModel, view: ConversorView):
    self.model = model
    self.view = view
    # Estado: True = Celsius a Fahrenheit | False = Fahrenheit a Celsius
    self.modo_c_a_f = True
    self.view.set_controller(self)

  def manejar_conversion(self):
    str_valor = self.view.obtener_valor_entrada()

    try:
      valor = float(str_valor)

      if self.modo_c_a_f:
        resultado = self.model.celsius_a_fahrenheit(valor)
        self.view.mostrar_resultado(resultado, "°F")
      else:
        resultado = self.model.fahrenheit_a_celsius(valor)
        self.view.mostrar_resultado(resultado, "°C")

    except ValueError:
      self.view.mostrar_error(
          "Por favor, introduce una temperatura numérica válida."
      )

  def invertir_modo(self):
    """Alterna la dirección de la conversión y actualiza la vista."""
    self.modo_c_a_f = not self.modo_c_a_f
    self.view.limpiar_salida()

    if self.modo_c_a_f:
      self.view.actualizar_etiquetas(
          "Grados Celsius (°C):", "Grados Fahrenheit (°F):", "Convertir a °F"
      )
    else:
      self.view.actualizar_etiquetas(
          "Grados Fahrenheit (°F):", "Grados Celsius (°C):", "Convertir a °C"
      )


# ==========================================
# PUNTO DE ENTRADA
# ==========================================
if __name__ == "__main__":
  modelo = ConversorModel()
  vista = ConversorView()
  controlador = ConversorController(modelo, vista)

  vista.mainloop()