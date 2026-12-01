"""Interfaz gráfica del kardex digital de la Óptica Giem (tkinter).

Es una "ventana" para usar el MISMO programa de siempre: no repite ningún algoritmo.
Cada botón llama a las funciones que ya existen en los otros módulos:

    registro.registrar_paciente / registro.actualizar_medidas
    busqueda.buscar_por_dni / busqueda.buscar_por_apellido
    ordenamiento.ordenar_por_nombre
    persistencia.cargar_desde_archivo / guardar_en_archivo / crear_respaldo

Ejecutar:   python src/interfaz.py
(tkinter viene incluido con Python en Windows; no hay que instalar nada.)

OJO sobre la contraseña: es solo una "puerta" para la demostración (que no cualquiera
abra el programa). NO cifra el archivo de datos, así que no es seguridad real.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import busqueda
import datos
import ordenamiento
import persistencia
import registro
import validaciones

# ---------- Contraseña de demostración (cámbiala aquí si quieres) ----------
CONTRASENA = "giem2026"

# ---------- Colores ----------
AZUL = "#1F3A5F"
VERDE = "#2A9D8F"
FONDO = "#F4F7FA"
BLANCO = "#FFFFFF"
GRIS = "#5B6B7C"
ROJO = "#C0392B"

FUENTE = "Segoe UI"


class Aplicacion:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Kardex digital - Óptica Giem")
        self.ventana.geometry("1020x660")
        self.ventana.minsize(900, 600)
        self.ventana.configure(bg=FONDO)
        self.ventana.protocol("WM_DELETE_WINDOW", self.salir)
        self.configurar_estilos()

        # Se cargan los pacientes del archivo (igual que hace main.py al arrancar)
        self.omitidas = persistencia.cargar_desde_archivo()

        self.marco_actual = None
        self.mostrar_portada()

    # ------------------------------------------------------------------
    # Estilos
    # ------------------------------------------------------------------
    def configurar_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("TFrame", background=FONDO)
        estilo.configure("TLabel", background=FONDO, foreground=AZUL, font=(FUENTE, 10))
        estilo.configure("TNotebook", background=FONDO, borderwidth=0)
        estilo.configure("TNotebook.Tab", font=(FUENTE, 10, "bold"), padding=(18, 8),
                         background="#DCE4EC", foreground=AZUL)
        estilo.map("TNotebook.Tab", background=[("selected", BLANCO)],
                   foreground=[("selected", VERDE)])
        estilo.configure("TButton", font=(FUENTE, 10, "bold"), padding=(14, 7),
                         background=VERDE, foreground=BLANCO, borderwidth=0)
        estilo.map("TButton", background=[("active", AZUL)])
        estilo.configure("Sec.TButton", background="#DCE4EC", foreground=AZUL)
        estilo.map("Sec.TButton", background=[("active", "#C3CFDB")])
        estilo.configure("TEntry", padding=5)
        estilo.configure("Treeview", font=(FUENTE, 9), rowheight=26, background=BLANCO,
                         fieldbackground=BLANCO)
        estilo.configure("Treeview.Heading", font=(FUENTE, 9, "bold"), background=AZUL,
                         foreground=BLANCO, padding=6)
        estilo.map("Treeview.Heading", background=[("active", AZUL)])
        estilo.map("Treeview", background=[("selected", VERDE)])

    def cambiar_marco(self):
        if self.marco_actual is not None:
            self.marco_actual.destroy()
        self.marco_actual = tk.Frame(self.ventana, bg=FONDO)
        self.marco_actual.pack(fill="both", expand=True)
        return self.marco_actual

    # ------------------------------------------------------------------
    # Portada + contraseña
    # ------------------------------------------------------------------
    def mostrar_portada(self):
        marco = self.cambiar_marco()
        marco.configure(bg=AZUL)

        lienzo = tk.Canvas(marco, width=220, height=110, bg=AZUL, highlightthickness=0)
        lienzo.pack(pady=(70, 10))
        # Unos lentes dibujados con círculos
        lienzo.create_oval(15, 15, 95, 95, outline=BLANCO, width=6)
        lienzo.create_oval(125, 15, 205, 95, outline=BLANCO, width=6)
        lienzo.create_arc(90, 30, 130, 70, start=0, extent=180, style="arc",
                          outline=BLANCO, width=6)
        lienzo.create_line(15, 45, 0, 35, fill=BLANCO, width=6)
        lienzo.create_line(205, 45, 220, 35, fill=BLANCO, width=6)

        tk.Label(marco, text="ÓPTICA GIEM", font=(FUENTE, 34, "bold"), bg=AZUL,
                 fg=BLANCO).pack()
        tk.Label(marco, text="Kardex digital de pacientes", font=(FUENTE, 16), bg=AZUL,
                 fg="#BFD7EA").pack(pady=(0, 30))

        tk.Label(marco, text="Contraseña", font=(FUENTE, 10), bg=AZUL, fg=BLANCO).pack()
        self.clave = tk.StringVar()
        entrada = tk.Entry(marco, textvariable=self.clave, show="•", font=(FUENTE, 13),
                           justify="center", width=20, relief="flat")
        entrada.pack(pady=6, ipady=6)
        entrada.focus_set()
        entrada.bind("<Return>", lambda evento: self.entrar())
        self.mensaje_clave = tk.Label(marco, text="", font=(FUENTE, 10), bg=AZUL,
                                      fg="#FFB4A9")
        self.mensaje_clave.pack()
        ttk.Button(marco, text="Entrar", command=self.entrar).pack(pady=10)

        tk.Label(marco, text="Fundamentos de Programación (CIIN1205P) · UPN Cajamarca",
                 font=(FUENTE, 9), bg=AZUL, fg="#8FA9C4").pack(side="bottom", pady=(0, 6))
        tk.Label(marco, text="Bacon · Bardales · Escobar · Figueroa · Olortegui",
                 font=(FUENTE, 9), bg=AZUL, fg="#8FA9C4").pack(side="bottom")

    def entrar(self):
        if self.clave.get() == CONTRASENA:
            self.mostrar_principal()
        else:
            self.mensaje_clave.config(text="Contraseña incorrecta. Inténtalo de nuevo.")
            self.clave.set("")

    # ------------------------------------------------------------------
    # Pantalla principal (con pestañas)
    # ------------------------------------------------------------------
    def mostrar_principal(self):
        marco = self.cambiar_marco()
        marco.configure(bg=FONDO)

        barra = tk.Frame(marco, bg=AZUL, height=54)
        barra.pack(fill="x")
        tk.Label(barra, text="  ÓPTICA GIEM · Kardex digital", font=(FUENTE, 14, "bold"),
                 bg=AZUL, fg=BLANCO).pack(side="left", pady=12)
        ttk.Button(barra, text="Guardar y salir", style="Sec.TButton",
                   command=self.salir).pack(side="right", padx=12, pady=8)
        ttk.Button(barra, text="Guardar", style="Sec.TButton",
                   command=self.guardar).pack(side="right", pady=8)

        self.estado = tk.StringVar(value="Pacientes cargados: " + str(datos.cantidad()))
        if self.omitidas > 0:
            self.estado.set(self.estado.get() + "  (se omitieron " + str(self.omitidas)
                            + " línea(s) dañada(s) o repetida(s))")
        tk.Label(marco, textvariable=self.estado, anchor="w", font=(FUENTE, 9), bg="#DCE4EC",
                 fg=AZUL, padx=12, pady=4).pack(side="bottom", fill="x")

        pestanas = ttk.Notebook(marco)
        pestanas.pack(fill="both", expand=True, padx=14, pady=12)
        self.pestanas = pestanas
        self.crear_pestana_pacientes(pestanas)
        self.crear_pestana_registrar(pestanas)
        self.crear_pestana_actualizar(pestanas)
        self.crear_pestana_corregir(pestanas)
        self.crear_pestana_respaldo(pestanas)
        self.llenar_tabla(list(range(datos.cantidad())))

    # ------------------------------------------------------------------
    # Pestaña 1: lista, búsqueda y orden
    # ------------------------------------------------------------------
    def crear_pestana_pacientes(self, pestanas):
        pagina = ttk.Frame(pestanas, padding=12)
        pestanas.add(pagina, text="  Pacientes  ")

        arriba = ttk.Frame(pagina)
        arriba.pack(fill="x", pady=(0, 10))
        ttk.Label(arriba, text="Buscar por:").pack(side="left")
        self.tipo_busqueda = ttk.Combobox(arriba, values=["DNI", "Apellido", "Fecha (dd/mm/aaaa)"], width=9,
                                          state="readonly")
        self.tipo_busqueda.current(0)
        self.tipo_busqueda.pack(side="left", padx=6)
        self.texto_busqueda = tk.StringVar()
        entrada = ttk.Entry(arriba, textvariable=self.texto_busqueda, width=26)
        entrada.pack(side="left", padx=6)
        entrada.bind("<Return>", lambda evento: self.buscar())
        ttk.Button(arriba, text="Buscar", command=self.buscar).pack(side="left", padx=4)
        ttk.Button(arriba, text="Ver todos", style="Sec.TButton",
                   command=self.ver_todos).pack(side="left", padx=4)
        ttk.Button(arriba, text="Ordenar por apellido", command=self.ordenar).pack(side="right")

        columnas = ("dni", "nombre", "edad", "tel", "od", "oi", "dip", "material", "fecha", "serie")
        titulos = ("DNI", "Apellidos y nombres", "Edad", "Teléfono", "OD", "OI", "DIP",
                   "Material", "Visita", "Serie")
        anchos = (80, 165, 45, 85, 120, 120, 45, 95, 80, 95)
        contenedor = ttk.Frame(pagina)
        contenedor.pack(fill="both", expand=True)
        self.tabla = ttk.Treeview(contenedor, columns=columnas, show="headings")
        for columna, titulo, ancho in zip(columnas, titulos, anchos):
            self.tabla.heading(columna, text=titulo)
            self.tabla.column(columna, width=ancho, anchor="w")
        barra = ttk.Scrollbar(contenedor, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=barra.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        self.tabla.tag_configure("par", background="#EEF4F9")
        self.tabla.bind("<Double-1>", lambda evento: self.enviar_a_actualizar())

        ttk.Label(pagina, text="Doble clic sobre un paciente para actualizar sus medidas.",
                  foreground=GRIS).pack(anchor="w", pady=(8, 0))

    def llenar_tabla(self, posiciones):
        """Muestra en la tabla los pacientes de la lista "posiciones"."""
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for numero, i in enumerate(posiciones):
            serie = registro.calcular_serie(datos.medidas_od[i], datos.medidas_oi[i])
            valores = (datos.dnis[i], datos.nombres[i], datos.edades[i], datos.telefonos[i],
                       datos.medidas_od[i], datos.medidas_oi[i], datos.dips[i],
                       datos.materiales[i], datos.fechas[i], serie)
            etiqueta = ("par",) if numero % 2 == 1 else ()
            self.tabla.insert("", "end", values=valores, tags=etiqueta)

    def ver_todos(self):
        self.llenar_tabla(list(range(datos.cantidad())))
        self.estado.set("Pacientes registrados: " + str(datos.cantidad()))

    def buscar(self):
        texto = self.texto_busqueda.get()
        tipo = self.tipo_busqueda.get()
        if tipo == "DNI":
            posicion = busqueda.buscar_por_dni(texto)
            posiciones = [] if posicion == -1 else [posicion]
        elif tipo == "Apellido":
            posiciones = busqueda.buscar_por_apellido(texto)
        else:
            if not validaciones.validar_fecha(texto.strip()):
                self.estado.set("La fecha debe tener el formato dd/mm/aaaa y ser una fecha real.")
                return
            posiciones = busqueda.buscar_por_fecha(texto)
        self.llenar_tabla(posiciones)
        if len(posiciones) == 0:
            self.estado.set("No se encontró ningún paciente con ese dato.")
        else:
            self.estado.set("Se encontraron " + str(len(posiciones)) + " paciente(s).")

    def ordenar(self):
        comparaciones = ordenamiento.ordenar_por_nombre()
        self.llenar_tabla(list(range(datos.cantidad())))
        self.estado.set("Ordenados por apellido (" + str(comparaciones) + " comparaciones).")

    def enviar_a_actualizar(self):
        seleccion = self.tabla.selection()
        if len(seleccion) == 0:
            return
        dni = str(self.tabla.item(seleccion[0])["values"][0]).zfill(8)
        self.dni_actualizar.set(dni)
        self.pestanas.select(2)
        self.cargar_paciente_actualizar()

    # ------------------------------------------------------------------
    # Pestaña 2: registrar paciente
    # ------------------------------------------------------------------
    def crear_pestana_registrar(self, pestanas):
        pagina = ttk.Frame(pestanas, padding=20)
        pestanas.add(pagina, text="  Registrar paciente  ")
        ttk.Label(pagina, text="Todos los datos son obligatorios", font=(FUENTE, 12, "bold"),
                  foreground=VERDE).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        campos = [("DNI (8 dígitos)", "dni"),
                  ("Apellidos y nombres (Pérez Luna, Juan)", "nombre"),
                  ("Edad", "edad"),
                  ("Teléfono (9 dígitos)", "telefono"),
                  ("Ojo derecho: esfera/cilindro/eje (-2.00/-1.00/90)", "od"),
                  ("Ojo izquierdo: esfera/cilindro/eje (-1.75/0/0)", "oi"),
                  ("Distancia interpupilar en mm (62)", "dip"),
                  ("Material del lente", "material"),
                  ("Fecha de la visita (dd/mm/aaaa)", "fecha")]
        self.vars_registro = {}
        for fila, (etiqueta, clave) in enumerate(campos, start=1):
            ttk.Label(pagina, text=etiqueta).grid(row=fila, column=0, sticky="w", pady=4,
                                                  padx=(0, 16))
            variable = tk.StringVar()
            self.vars_registro[clave] = variable
            ttk.Entry(pagina, textvariable=variable, width=34).grid(row=fila, column=1,
                                                                    sticky="w", pady=4)
        botones = ttk.Frame(pagina)
        botones.grid(row=len(campos) + 1, column=0, columnspan=2, sticky="w", pady=14)
        ttk.Button(botones, text="Registrar", command=self.registrar).pack(side="left")
        ttk.Button(botones, text="Limpiar", style="Sec.TButton",
                   command=self.limpiar_registro).pack(side="left", padx=8)
        self.resultado_registro = tk.Label(pagina, text="", font=(FUENTE, 10, "bold"),
                                           bg=FONDO, wraplength=620, justify="left")
        self.resultado_registro.grid(row=len(campos) + 2, column=0, columnspan=2, sticky="w")

    def registrar(self):
        v = self.vars_registro
        aceptado, mensaje = registro.registrar_paciente(
            v["dni"].get(), v["nombre"].get(), v["edad"].get(), v["telefono"].get(),
            v["od"].get(), v["oi"].get(), v["dip"].get(), v["material"].get(), v["fecha"].get())
        if aceptado:
            self.resultado_registro.config(text="✔ " + mensaje, fg=VERDE)
            self.limpiar_registro(borrar_mensaje=False)
            self.ver_todos()
        else:
            self.resultado_registro.config(text="✖ " + mensaje, fg=ROJO)

    def limpiar_registro(self, borrar_mensaje=True):
        for variable in self.vars_registro.values():
            variable.set("")
        if borrar_mensaje:
            self.resultado_registro.config(text="")

    # ------------------------------------------------------------------
    # Pestaña 3: actualizar medidas (paciente que vuelve)
    # ------------------------------------------------------------------
    def crear_pestana_actualizar(self, pestanas):
        pagina = ttk.Frame(pestanas, padding=20)
        pestanas.add(pagina, text="  Actualizar medidas  ")
        ttk.Label(pagina, text="Paciente que vuelve a una nueva evaluación",
                  font=(FUENTE, 12, "bold"), foreground=VERDE).grid(row=0, column=0,
                                                                    columnspan=3, sticky="w",
                                                                    pady=(0, 12))
        ttk.Label(pagina, text="DNI del paciente").grid(row=1, column=0, sticky="w", pady=4,
                                                        padx=(0, 16))
        self.dni_actualizar = tk.StringVar()
        ttk.Entry(pagina, textvariable=self.dni_actualizar, width=18).grid(row=1, column=1,
                                                                           sticky="w")
        ttk.Button(pagina, text="Buscar", command=self.cargar_paciente_actualizar).grid(
            row=1, column=2, padx=8)
        self.paciente_actualizar = tk.Label(pagina, text="", font=(FUENTE, 10, "bold"),
                                            bg=FONDO, fg=AZUL, justify="left")
        self.paciente_actualizar.grid(row=2, column=0, columnspan=3, sticky="w", pady=8)

        campos = [("Nuevo ojo derecho: esfera/cilindro/eje", "od"),
                  ("Nuevo ojo izquierdo: esfera/cilindro/eje", "oi"),
                  ("Distancia interpupilar en mm", "dip"),
                  ("Material del lente", "material"),
                  ("Fecha de la visita (dd/mm/aaaa)", "fecha")]
        self.vars_actualizar = {}
        for fila, (etiqueta, clave) in enumerate(campos, start=3):
            ttk.Label(pagina, text=etiqueta).grid(row=fila, column=0, sticky="w", pady=4,
                                                  padx=(0, 16))
            variable = tk.StringVar()
            self.vars_actualizar[clave] = variable
            ttk.Entry(pagina, textvariable=variable, width=34).grid(row=fila, column=1,
                                                                    columnspan=2, sticky="w")
        ttk.Button(pagina, text="Actualizar medidas", command=self.actualizar).grid(
            row=8, column=0, sticky="w", pady=14)
        self.resultado_actualizar = tk.Label(pagina, text="", font=(FUENTE, 10, "bold"),
                                             bg=FONDO, wraplength=620, justify="left")
        self.resultado_actualizar.grid(row=9, column=0, columnspan=3, sticky="w")

    def cargar_paciente_actualizar(self):
        posicion = busqueda.buscar_por_dni(self.dni_actualizar.get())
        if posicion == -1:
            self.paciente_actualizar.config(text="No se encontró ningún paciente con ese DNI.",
                                            fg=ROJO)
            return
        self.paciente_actualizar.config(
            text=datos.nombres[posicion] + "\nMedidas actuales: OD " + datos.medidas_od[posicion]
            + " | OI " + datos.medidas_oi[posicion], fg=AZUL)

    def actualizar(self):
        posicion = busqueda.buscar_por_dni(self.dni_actualizar.get())
        if posicion == -1:
            self.resultado_actualizar.config(text="✖ No se encontró ningún paciente con ese DNI.",
                                             fg=ROJO)
            return
        v = self.vars_actualizar
        aceptado, mensaje = registro.actualizar_medidas(
            posicion, v["od"].get(), v["oi"].get(), v["dip"].get(), v["material"].get(),
            v["fecha"].get())
        if aceptado:
            self.resultado_actualizar.config(text="✔ " + mensaje, fg=VERDE)
            for variable in v.values():
                variable.set("")
            self.cargar_paciente_actualizar()
            self.ver_todos()
        else:
            self.resultado_actualizar.config(text="✖ " + mensaje, fg=ROJO)

    # ------------------------------------------------------------------
    # Pestaña 4: corregir datos personales
    # ------------------------------------------------------------------
    def crear_pestana_corregir(self, pestanas):
        pagina = ttk.Frame(pestanas, padding=20)
        pestanas.add(pagina, text="  Corregir datos personales  ")
        ttk.Label(pagina, text="Corregir DNI, nombre, edad o teléfono de un paciente",
                  font=(FUENTE, 12, "bold"), foreground=VERDE).grid(row=0, column=0,
                                                                    columnspan=3, sticky="w",
                                                                    pady=(0, 12))
        ttk.Label(pagina, text="DNI actual del paciente").grid(row=1, column=0, sticky="w",
                                                               pady=4, padx=(0, 16))
        self.dni_corregir = tk.StringVar()
        ttk.Entry(pagina, textvariable=self.dni_corregir, width=18).grid(row=1, column=1,
                                                                         sticky="w")
        ttk.Button(pagina, text="Buscar", command=self.cargar_paciente_corregir).grid(
            row=1, column=2, padx=8)
        self.paciente_corregir = tk.Label(pagina, text="Busca al paciente para ver sus datos.",
                                          font=(FUENTE, 10), bg=FONDO, fg=GRIS, justify="left")
        self.paciente_corregir.grid(row=2, column=0, columnspan=3, sticky="w", pady=8)

        campos = [("DNI (8 dígitos)", "dni"), ("Apellidos y nombres", "nombre"),
                  ("Edad", "edad"), ("Teléfono (9 dígitos)", "telefono")]
        self.vars_corregir = {}
        for fila, (etiqueta, clave) in enumerate(campos, start=3):
            ttk.Label(pagina, text=etiqueta).grid(row=fila, column=0, sticky="w", pady=4,
                                                  padx=(0, 16))
            variable = tk.StringVar()
            self.vars_corregir[clave] = variable
            ttk.Entry(pagina, textvariable=variable, width=34).grid(row=fila, column=1,
                                                                    columnspan=2, sticky="w")
        ttk.Button(pagina, text="Guardar correcciones", command=self.corregir).grid(
            row=7, column=0, sticky="w", pady=14)
        self.resultado_corregir = tk.Label(pagina, text="", font=(FUENTE, 10, "bold"),
                                           bg=FONDO, wraplength=620, justify="left")
        self.resultado_corregir.grid(row=8, column=0, columnspan=3, sticky="w")
        self.posicion_corregir = -1

    def cargar_paciente_corregir(self):
        posicion = busqueda.buscar_por_dni(self.dni_corregir.get())
        self.posicion_corregir = posicion
        if posicion == -1:
            self.paciente_corregir.config(text="No se encontró ningún paciente con ese DNI.",
                                          fg=ROJO)
            for variable in self.vars_corregir.values():
                variable.set("")
            return
        self.paciente_corregir.config(text="Paciente encontrado. Cambia lo que haga falta.",
                                      fg=AZUL)
        self.vars_corregir["dni"].set(datos.dnis[posicion])
        self.vars_corregir["nombre"].set(datos.nombres[posicion])
        self.vars_corregir["edad"].set(str(datos.edades[posicion]))
        self.vars_corregir["telefono"].set(datos.telefonos[posicion])

    def corregir(self):
        if self.posicion_corregir == -1:
            self.resultado_corregir.config(text="✖ Primero busca al paciente por su DNI.", fg=ROJO)
            return
        v = self.vars_corregir
        aceptado, mensaje = registro.corregir_datos_personales(
            self.posicion_corregir, v["dni"].get(), v["nombre"].get(), v["edad"].get(),
            v["telefono"].get())
        if aceptado:
            self.resultado_corregir.config(text="✔ " + mensaje, fg=VERDE)
            self.dni_corregir.set(datos.dnis[self.posicion_corregir])
            self.ver_todos()
        else:
            self.resultado_corregir.config(text="✖ " + mensaje, fg=ROJO)

    # ------------------------------------------------------------------
    # Pestaña 5: copia de respaldo
    # ------------------------------------------------------------------
    def crear_pestana_respaldo(self, pestanas):
        pagina = ttk.Frame(pestanas, padding=20)
        pestanas.add(pagina, text="  Copia de respaldo  ")
        ttk.Label(pagina, text="Guardar una copia de los pacientes (por ejemplo, en una USB)",
                  font=(FUENTE, 12, "bold"), foreground=VERDE).pack(anchor="w", pady=(0, 14))
        fila = ttk.Frame(pagina)
        fila.pack(anchor="w")
        self.carpeta_respaldo = tk.StringVar()
        ttk.Entry(fila, textvariable=self.carpeta_respaldo, width=50).pack(side="left")
        ttk.Button(fila, text="Examinar...", style="Sec.TButton",
                   command=self.elegir_carpeta).pack(side="left", padx=8)
        ttk.Button(pagina, text="Crear copia de respaldo", command=self.respaldar).pack(
            anchor="w", pady=16)
        self.resultado_respaldo = tk.Label(pagina, text="", font=(FUENTE, 10, "bold"),
                                           bg=FONDO, wraplength=700, justify="left")
        self.resultado_respaldo.pack(anchor="w")

    def elegir_carpeta(self):
        carpeta = filedialog.askdirectory(title="Carpeta para la copia de respaldo")
        if carpeta != "":
            self.carpeta_respaldo.set(carpeta)

    def respaldar(self):
        creado, resultado = persistencia.crear_respaldo(self.carpeta_respaldo.get())
        if creado:
            self.resultado_respaldo.config(text="✔ Copia creada en: " + resultado, fg=VERDE)
        else:
            self.resultado_respaldo.config(text="✖ " + resultado, fg=ROJO)

    # ------------------------------------------------------------------
    # Guardar y salir
    # ------------------------------------------------------------------
    def guardar(self):
        cantidad = persistencia.guardar_en_archivo()
        self.estado.set("Se guardaron " + str(cantidad) + " paciente(s) en el archivo.")

    def salir(self):
        # Si todavía está en la portada (no entró), no hay nada que guardar
        if hasattr(self, "estado"):
            persistencia.guardar_en_archivo()
        self.ventana.destroy()

    def ejecutar(self):
        self.ventana.mainloop()


def main():
    Aplicacion().ejecutar()


if __name__ == "__main__":
    main()
