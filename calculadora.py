import customtkinter as ctk

# Configuración visual en azul
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class CalculatorApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Configuración de la ventana principal
        self.title("Calculadora")
        self.geometry("360x480")
        self.resizable(False, False)

        # Variable para almacenar la expresión matemática actual
        self.expression = ""

        self.init_ui()

    def init_ui(self):
        """Inicializa la pantalla y la botonera de la calculadora."""

        # 1. Pantalla de visualización (Display)
        self.display = ctk.CTkEntry(
            self,
            font=ctk.CTkFont(size=32, weight="bold"),
            justify="right",
            height=70,
            corner_radius=10,
            fg_color="#1E293B",  # Fondo oscuro para contraste
            border_color="#3B82F6",  # Borde azul
        )
        self.display.pack(fill="x", padx=20, pady=(20, 15))
        self.display.insert(0, "0")

        # 2. Contenedor para los botones (Grid/Rejilla)
        self.grid_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.grid_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Configurar pesos de filas y columnas para que se distribuyan uniformemente
        for i in range(5):  # 5 filas de botones
            self.grid_frame.rowconfigure(i, weight=1)
        for j in range(4):  # 4 columnas de botones
            self.grid_frame.columnconfigure(j, weight=1)

        # Definición de los botones: (Texto, Fila, Columna, Tipo de Botón)
        buttons = [
            ("C", 0, 0, "clear"),
            ("(", 0, 1, "op"),
            (")", 0, 2, "op"),
            ("/", 0, 3, "op"),
            ("7", 1, 0, "num"),
            ("8", 1, 1, "num"),
            ("9", 1, 2, "num"),
            ("*", 1, 3, "op"),
            ("4", 2, 0, "num"),
            ("5", 2, 1, "num"),
            ("6", 2, 2, "num"),
            ("-", 2, 3, "op"),
            ("1", 3, 0, "num"),
            ("2", 3, 1, "num"),
            ("3", 3, 2, "num"),
            ("+", 3, 3, "op"),
            ("0", 4, 0, "num"),
            (".", 4, 1, "num"),
            ("=", 4, 2, "equal"),  # Ocupará 2 columnas
        ]

        self.create_buttons(buttons)

    def create_buttons(self, buttons):
        """Recorre la lista y dibuja los botones con su respectivo estilo gráfico."""
        for text, row, col, b_type in buttons:

            # Estilos personalizados según la función del botón
            if b_type == "num":
                fg_col = "#334155"  # Gris pizarra suave
                hov_col = "#475569"
                text_col = "#FFFFFF"
            elif b_type == "op":
                fg_col = "#1E293B"  # Oscuro con texto azul
                hov_col = "#334155"
                text_col = "#3B82F6"
            elif b_type == "clear":
                fg_col = "#EF4444"  # Rojo para borrar
                hov_col = "#DC2626"
                text_col = "#FFFFFF"
            elif b_type == "equal":
                fg_col = "#3B82F6"  # Azul principal para el resultado
                hov_col = "#2563EB"
                text_col = "#FFFFFF"

            # Crear el botón de CustomTkinter
            btn = ctk.CTkButton(
                self.grid_frame,
                text=text,
                font=ctk.CTkFont(size=20, weight="bold"),
                fg_color=fg_col,
                hover_color=hov_col,
                text_color=text_col,
                corner_radius=8,
                command=lambda t=text: self.on_button_click(t),
            )

            # Caso especial: El botón "=" se extiende a lo ancho
            if text == "=":
                btn.grid(
                    row=row,
                    column=col,
                    columnspan=2,
                    sticky="nsew",
                    padx=4,
                    pady=4,
                )
            else:
                btn.grid(row=row, column=col, sticky="nsew", padx=4, pady=4)

    def on_button_click(self, char):
        """Maneja los eventos de clic en los botones."""
        if char == "C":
            self.expression = ""
            self.update_display("0")
        elif char == "=":
            try:
                # Evalúa la cadena matemática de forma segura básica
                if self.expression:
                    result = str(eval(self.expression))
                    # Si el resultado es un entero flotante ej: 5.0, lo simplifica a 5
                    if result.endswith(".0"):
                        result = result[:-2]
                    self.update_display(result)
                    self.expression = result  # Permite seguir operando sobre el resultado
            except ZeroDivisionError:
                self.update_display("Error: /0")
                self.expression = ""
            except Exception:
                self.update_display("Error")
                self.expression = ""
        else:
            # Evita acumular caracteres sobre un cero inicial limpio
            if self.expression == "" and char in "0123456789.()":
                self.expression = char
            else:
                self.expression += char
            self.update_display(self.expression)

    def update_display(self, text):
        """Actualiza el texto en la pantalla de entrada."""
        self.display.configure(state="normal")
        self.display.delete(0, "end")
        self.display.insert(0, text)


if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()