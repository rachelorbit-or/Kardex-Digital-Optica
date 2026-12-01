# Kardex digital – Óptica Giem

Programa en Python para registrar los datos de los pacientes de una óptica
(DNI, nombres, edad, teléfono, medidas de cada ojo, DIP, material y fecha), buscarlos,
listarlos ordenados, buscarlos por fecha de visita, actualizar sus medidas cuando vuelven,
corregir sus datos personales y sacar una copia de respaldo.
Reemplaza el cuaderno de papel (kardex) por un archivo digital.
Se puede usar **en consola** (`main.py`) o **con ventanas** (`interfaz.py`).

Proyecto del curso **Fundamentos de Programación (CIIN1205P)** – UPN Cajamarca.
Docente: Ing. Díaz Cabellos Frank.

## Integrantes
- Bacon Hilario José
- Bardales Vílchez Daryem Anthony
- Escobar Huamán Evelin Noemi
- Figueroa Chaupe Brayan Erick
- Olortegui Rodríguez Ana Raquel

## Cómo ejecutarlo
Solo necesita Python 3.8 o más. No hay que instalar nada.

**En consola:**

    python src/main.py

Menú de 9 opciones: 1 Registrar paciente · 2 Buscar por DNI · 3 Buscar por apellido ·
4 Buscar por fecha de visita · 5 Listar ordenados por apellido ·
6 Actualizar medidas de un paciente · 7 Corregir datos personales de un paciente ·
8 Crear copia de respaldo · 9 Guardar y salir.

**Con ventanas (interfaz gráfica):**

    python src/interfaz.py

Tiene portada con contraseña y cinco pestañas (Pacientes, Registrar paciente,
Actualizar medidas, Corregir datos personales, Copia de respaldo). La búsqueda de la
pestaña Pacientes puede ser por DNI, por apellido o por fecha. Usa los mismos módulos que la consola.
La contraseña de demostración está al inicio de `src/interfaz.py` (`CONTRASENA`).
Es solo una puerta para la demostración: no cifra los datos.

Para ver el programa con datos de ejemplo (inventados), copiar
`data/ejemplo_pacientes.txt` como `data/pacientes.txt` antes de ejecutar.

## Cómo correr las pruebas

    python tests/ejecutar_todo.py

Corre las **200 pruebas automáticas** (validaciones, registro, búsqueda, ordenamiento,
persistencia y menú). También se puede correr una sola: `python tests/test_registro.py`.

Prueba de eficiencia con 1,000 pacientes inventados (comparaciones y tiempos):

    python tests/prueba_eficiencia.py

## Estructura (un módulo por algoritmo)

| Archivo | Qué hace |
|---|---|
| `src/datos.py` | Los 9 arreglos paralelos donde viven los datos en memoria |
| `src/validaciones.py` | Revisa cada dato antes de guardarlo (DNI, nombre, edad, medidas, fecha...) |
| `src/registro.py` | Algoritmo 3: registrar paciente, actualizar medidas, corregir datos personales y cálculo de la serie de precio |
| `src/busqueda.py` | Algoritmo 1: búsqueda secuencial por DNI, por apellido y por fecha de visita |
| `src/ordenamiento.py` | Algoritmo 2: ordenamiento burbuja por apellido |
| `src/reportes.py` | Cómo se muestra un paciente en pantalla |
| `src/persistencia.py` | Guardar y cargar el archivo de texto (con escritura segura) y respaldo |
| `src/main.py` | Menú principal en consola (9 opciones) |
| `src/interfaz.py` | Interfaz gráfica (tkinter): portada, contraseña y pestañas |
| `tests/` | 200 pruebas automáticas de cada módulo y la prueba de eficiencia |
| `data/ejemplo_pacientes.txt` | 5 pacientes **inventados** para probar |
| `docs/` | Informe y pseudocódigos de PSeInt (`docs/pseint/`) |
| `docs/PLAN_COMMITS.md` | Reparto del trabajo y orden de commits |

## Formato del archivo de datos
Una línea por paciente, 9 datos separados por `;`:

    DNI;Apellidos, Nombres;edad;teléfono;medida OD;medida OI;DIP;material;fecha

Cada medida es `esfera/cilindro/eje` (ejemplo `-2.00/-1.00/90`).

## Reglas de validación (propuesta del equipo, por confirmar con el dueño)
DNI de 8 dígitos · nombre con formato `Apellidos, Nombres` · edad 1–110 · teléfono de 9 dígitos ·
esfera −20 a +20 · |cilindro| hasta 6 · eje 0–180 · DIP 40–80 mm · fecha real dd/mm/aaaa (2000–2100) ·
todos los datos obligatorios · DNI no repetido.

## Serie de precio
Se calcula con el mayor |cilindro| entre los dos ojos: hasta 2.00 → primera serie,
hasta 4.00 → segunda, hasta 6.00 → tercera.

## Privacidad
Las medidas de los lentes son datos de salud. **Nunca subir `data/pacientes.txt`**
(está en `.gitignore`). Para pruebas y capturas usar solo datos inventados.
