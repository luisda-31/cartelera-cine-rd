Aquí tienes tu `README.md` completamente limpio, real, sin errores y adaptado directamente a tu usuario de GitHub (`luisda-31`) y a tu carpeta actual (`cartelera-cine-rd`).

Copia y pega este contenido en tu `README.md`:

```markdown
# CineMax RD - Sistema de Reservas de Cine (CLI)

Aplicación interactiva de consola desarrollada en **Python 3** para gestionar la cartelera semanal, visualización de salas, reservación y cancelación de asientos del cine **CineMax**, con programación inspirada en la cartelera de **Caribbean Cinemas República Dominicana**.

---

## Características principales

- **Cartelera semanal rotativa (Lunes a Domingo):** 5 salas con programación dinámica que rota horarios y formatos (`Normal`, `3D`, `4DX`, `CXC`) cada día de la semana.
- **Películas incluidas:**
  - *Heidi - El rescate del Lince*
  - *La niña que salvó la Navidad*
  - *Noche Sin Paz 2*
  - *La nueva Focker*
  - *La Esquina Ta en Candela*
- **Mapa visual de asientos (Matriz 5x6):** Disposición de 30 asientos por función (`A1` hasta `E6`), identificando asientos libres (`.`) y ocupados (`X`).
- **Navegación por índices:** Selección numérica para elegir días de la semana (`1-7`) y funciones del día (`1-5`), evitando errores de escritura en horarios o nombres.
- **Gestión completa de reservas:**
  - Reservar asientos registrando el nombre del cliente.
  - Cancelar reservas activas y liberar el asiento automáticamente.
  - Consultar disponibilidad detallada por función y por día (asientos libres, ocupados y porcentaje de ocupación).
- **Arquitectura modular y manejo de excepciones:** Separación clara de responsabilidades junto con validación de entradas y excepciones personalizadas.

---

## Estructura del proyecto

```text
cartelera-cine-rd/
├── src/
│   ├── __init__.py      # Inicialización del paquete
│   ├── cartelera.py     # Programación semanal rotativa de las 5 salas
│   ├── modelos.py       # Matriz de asientos 5x6 y utilidades de coordenadas (A1-E6)
│   └── taquilla.py      # Lógica de negocio, validaciones y excepciones personalizadas
├── main.py              # Interfaz de consola y menú interactivo
├── .gitignore           # Exclusión de entorno virtual y archivos temporales
└── README.md            # Documentación del proyecto

```

---

## Requisitos e instalación

1. Tener instalado **Python 3.10 o superior**.
2. Clonar este repositorio y acceder a la carpeta del proyecto:
```bash
git clone [https://github.com/luisda-31/cartelera-cine-rd.git](https://github.com/luisda-31/cartelera-cine-rd.git)
cd cartelera-cine-rd

```


3. Crear y activar el entorno virtual:
* **Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

```


* **Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate

```





---

## Ejecución

Con el entorno virtual activado, ejecuta el archivo principal:

```bash
python main.py

```

### Opciones del menú principal

1. **Ver cartelera de un día**
2. **Mostrar asientos**
3. **Reservar asiento**
4. **Cancelar reserva**
5. **Ver disponibilidad**
6. **Salir**

---

## Autor

**Luis David Rodriguez**

GitHub: [@luisda-31](https://github.com/luisda-31)

```

---

### Comandos en la consola de VS Code para subirlo a tu GitHub

Asegúrate de haber creado en `[https://github.com/luisda-31](https://github.com/luisda-31)` el repositorio vacío llamado **`cartelera-cine-rd`** y ejecuta en tu terminal:

```powershell
git init
git add .
git commit -m "feat: CineMax weekly reservation system CLI in Python"
git branch -M main
git remote add origin https://github.com/luisda-31/cartelera-cine-rd.git
git push -u origin main

```

Si ya tenías conectado el repositorio remoto y solo vas a subir los últimos cambios:

```powershell
git add .
git commit -m "docs: update README with project details and author info"
git push

```