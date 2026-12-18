import tkinter as tk
from tkinter import messagebox


# ==========================================
# 1. MODELO (Sin cambios)
# ==========================================
class SumaModel:

  def __init__(self):
    self.resultado = 0.0

  def sumar(self, num1: float, num2: float) -> float:
    """Realiza la operación matemática y guarda el estado."""
    self.resultado = num1 + num2
    return self.resultado


# ==========================================
# 2. VISTA (Modificada para usar un Entry en el resultado)
# ==========================================
class SumaView(tk.Tk):

  def __init__(self):
    super().__init__()
    self.title("Sumadora MVC")
    self.geometry("300x260")  # Un poco más alta para el nuevo campo
    self.resizable(False, False)

    self.controller = None
    self._crear_widgets()

  def _crear_widgets(self):
    """Configura y posiciona los elementos visuales."""
    # Número 1
    tk.Label(self, text="Primer número:", font=("Arial", 10)).pack(
        pady=(15, 2)
    )
    self.entry_num1 = tk.Entry(self, justify="center")
    self.entry_num1.pack(pady=2)

    # Número 2
    tk.Label(self, text="Segundo número:", font=("Arial", 10)).pack(
        pady=(10, 2)
    )
    self.entry_num2 = tk.Entry(self, justify="center")
    self.entry_num2.pack(pady=2)

    # Botón Sumar
    self.btn_sumar = tk.Button(
        self, text="Sumar", bg="#4CAF50", fg="white", width=15
    )
    self.btn_sumar.pack(pady=15)

    # Textbox de Resultado (Solo lectura)
    tk.Label(self, text="Resultado:", font=("Arial", 10, "bold")).pack(
        pady=(5, 2)
    )
    self.entry_resultado = tk.Entry(
        self, justify="center", state="readonly", font=("Arial", 10, "bold")
    )
    self.entry_resultado.pack(pady=2)

  def set_controller(self, controller):
    """Vincula la vista con su controlador y asigna el evento del botón."""
    self.controller = controller
    self.btn_sumar.config(command=self.controller.manejar_suma)

  def obtener_numeros(self) -> tuple[str, str]:
    """Devuelve el texto ingresado en ambos campos."""
    return self.entry_num1.get(), self.entry_num2.get()

  def mostrar_resultado(self, resultado: float):
    """Habilita el campo temporalmente, escribe el resultado y lo vuelve a bloquear."""
    self.entry_resultado.config(state="normal")  # 1. Desbloquear
    self.entry_resultado.delete(0, tk.END)  # 2. Limpiar valor anterior
    self.entry_resultado.insert(0, f"{resultado:g}")  # 3. Insertar nuevo valor
    self.entry_resultado.config(state="readonly")  # 4. Volver a bloquear

  def mostrar_error(self, mensaje: str):
    """Muestra una ventana emergente de error."""
    messagebox.showerror("Error de entrada", mensaje)


# ==========================================
# 3. CONTROLADOR (Sin cambios)
# ==========================================
class SumaController:

  def __init__(self, model: SumaModel, view: SumaView):
    self.model = model
    self.view = view
    self.view.set_controller(self)

  def manejar_suma(self):
    str_num1, str_num2 = self.view.obtener_numeros()

    try:
      num1 = float(str_num1)
      num2 = float(str_num2)

      resultado = self.model.sumar(num1, num2)
      self.view.mostrar_resultado(resultado)

    except ValueError:
      self.view.mostrar_error("Por favor, introduce solo números válidos.")


# ==========================================
# PUNTO DE ENTRADA
# ==========================================
if __name__ == "__main__":
  modelo = SumaModel()
  vista = SumaView()
  controlador = SumaController(modelo, vista)

  vista.mainloop()