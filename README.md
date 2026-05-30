# Chatbot de Soporte IT Nivel 1

Trabajo Práctico Integrador — Organización Empresarial  
Tecnicatura Universitaria en Programación (TUP) — Modalidad a Distancia  
**Alumno:** Joel Cordero

**Repositorio:** https://github.com/joelC16/TPI-OE

El informe del TPI (BPMN, análisis sistémico, uso de IA) está en `TPI-OE.pdf`. Este README detalla despliegue, manual, pruebas y diccionario de datos.

---

## Descripción

Chatbot web que automatiza el proceso de soporte técnico interno de nivel 1 para **SION** (empresa ficticia de telecomunicaciones). El sistema permite a los empleados reportar problemas técnicos, recibir guías de autosolución y generar tickets de soporte de forma automática, reemplazando el proceso manual e informal actual.

El flujo implementado sigue el diagrama BPMN to-be del TPI:

1. El empleado ingresa su legajo → **Gateway 1:** validación contra la base de empleados
2. Selecciona una categoría de problema
3. Sigue los pasos de autosolución
4. Indica si se resolvió → **Gateway 2:** ticket **Resuelto** o **Escalado**

---

## Estructura del proyecto

```
Bot_Soporte_IT/
├── index.html          # Chatbot (HTML + CSS + JavaScript)
├── servidor.py         # Servidor local: sirve la web y guarda tickets en CSV
├── bd/
│   ├── empleados.csv   # Empleados registrados (consulta al validar legajo)
│   ├── categorias.csv  # Categorías de problemas y pasos de autosolución
│   └── tickets.csv     # Tickets generados (se agregan filas al crear uno nuevo)
├── docs/               # Borradores y apuntes del informe
├── README.md
└── TPI-OE.pdf          # Informe del trabajo práctico (PDF entrega)
```

---

## Requisitos

- **Python 3** (incluido en Windows 10/11; verificar con `python --version`)
- Navegador moderno (Chrome, Firefox o Edge)

No se requieren frameworks, librerías externas ni instalación de paquetes adicionales.

---

## Cómo ejecutar

Se usa un servidor local incluido en el proyecto.

1. Cloná o descargá el repositorio
2. Abrí una terminal en la carpeta del proyecto
3. Ejecutá:

```bash
python servidor.py
```

4. Abrí el navegador en: **http://localhost:8000**
5. El chatbot carga los CSV y arranca automáticamente
6. Para detener el servidor: `Ctrl + C` en la terminal

---

## Manual de usuario

1. Con el servidor corriendo, abrí **http://localhost:8000** en el navegador
2. El bot saluda y pide el **número de legajo**. Escribilo y presioná Enter o el botón de envío
3. Si el legajo es válido, el bot muestra tu nombre y las **categorías** disponibles (botones)
4. Elegí la categoría que corresponda a tu problema
5. Seguí los **pasos de autosolución** en orden
6. Respondé si el problema se resolvió o no
7. El sistema genera un **ticket** con número, estado y hora
8. Si el ticket quedó **Resuelto**, el bot puede preguntar si necesitás ayuda con **otro problema** (reinicia el flujo) o finalizar
9. Podés ver todos los tickets en la sección **"Ver base de datos"** al pie de la página, o abriendo `bd/tickets.csv`

### Legajos de prueba

| Legajo | Nombre           | Área             |
|--------|------------------|------------------|
| 1001   | Ana García       | Administración   |
| 1002   | Carlos López     | Ventas           |
| 1003   | María Pérez      | Contabilidad     |
| 1004   | Juan Rodríguez   | Logística        |
| 1005   | Laura Martínez   | RRHH             |

---

## Funcionalidades

- Validación de legajo contra `bd/empleados.csv`
- Categorías y pasos cargados desde `bd/categorias.csv`
- Generación automática de tickets con número, estado y hora
- Persistencia de tickets en `bd/tickets.csv` (cada ticket nuevo se agrega al archivo)
- Dos estados de ticket: **Resuelto** o **Escalado**
- Escalado a técnico con aviso de contacto en menos de 2 horas
- Máquina de estados que controla el flujo de la conversación
- Manejo de caminos infelices (ver tabla más abajo)
- Tras un ticket **Resuelto**, opción de iniciar una **nueva consulta** sin recargar la página
- Tabla de tickets visible en la misma página
- Diagramas BPMN as-is y to-be: ver `TPI-OE.pdf`

---

## Máquina de estados

| Estado               | Descripción                                      |
|----------------------|--------------------------------------------------|
| INICIO               | Estado inicial, el bot aún no comenzó el flujo   |
| PEDIR_LEGAJO         | El bot aguarda el número de legajo               |
| PEDIR_CATEGORIA      | Legajo válido, se aguarda selección de categoría |
| MOSTRAR_PASOS        | Se muestran los pasos de autosolución            |
| CONFIRMAR_RESOLUCION | Se aguarda confirmación del usuario              |
| FIN                  | Proceso finalizado (resuelto o escalado)         |

---

## Caminos infelices (pruebas de robustez)

| Situación                         | Entrada del usuario              | Respuesta del bot                                              |
|-----------------------------------|----------------------------------|----------------------------------------------------------------|
| Legajo inexistente                | Ej: `9999`                       | Informa error, muestra intento (1/3) y pide reingreso          |
| Tres intentos fallidos            | Tres legajos incorrectos         | Bloquea el flujo y deriva al interno **210** de IT             |
| Texto cuando se esperan botones   | Escribe en lugar de hacer clic   | Indica que debe usar los botones disponibles                   |
| Campo vacío                       | Envía sin escribir nada          | No reacciona                                                   |
| Escribir después del fin          | Cualquier texto tras el cierre   | Informa que la conversación finalizó y sugiere recargar        |
| Servidor no iniciado              | Abrir sin `servidor.py`          | Muestra error al cargar CSV y cómo iniciar el servidor         |

---

## Base de datos (archivos CSV)

La persistencia se implementa con archivos CSV en la carpeta `bd/`, simulando una base de datos según lo requerido por la consigna del TPI.

### `bd/empleados.csv`

| Campo   | Tipo   | Descripción                          |
|---------|--------|--------------------------------------|
| legajo  | String | Identificador único (ej: `"1001"`)   |
| nombre  | String | Nombre completo del empleado         |
| area    | String | Área de la empresa                   |

### `bd/categorias.csv`

| Campo  | Tipo   | Descripción                                              |
|--------|--------|----------------------------------------------------------|
| id     | String | Identificador de la categoría (`1` a `4`)                |
| label  | String | Nombre visible (ej: `"PC / Hardware"`)                   |
| pasos  | String | Pasos de autosolución separados por `\|` (pipe)          |

### `bd/tickets.csv`

| Campo     | Tipo   | Descripción                              |
|-----------|--------|------------------------------------------|
| id        | Number | Número de ticket autogenerado (desde 101) |
| legajo    | String | Legajo del empleado                      |
| nombre    | String | Nombre del empleado                      |
| area      | String | Área del empleado                        |
| categoria | String | Tipo de problema reportado               |
| estado    | String | `"Resuelto"` o `"Escalado"`              |
| hora      | String | Hora de generación (formato local)       |

### Flujo de datos

- **Lectura:** al iniciar, `index.html` carga los tres CSV con `fetch()`
- **Escritura:** al generar un ticket, el frontend envía un POST a `/api/ticket` y `servidor.py` agrega una fila a `bd/tickets.csv`

---

## Tecnologías utilizadas

| Componente        | Tecnología                                      |
|-------------------|-------------------------------------------------|
| Frontend          | HTML5, CSS3, JavaScript (vanilla, sin frameworks) |
| Backend / servidor| Python 3 (`http.server`, módulos `csv` y `json`) |
| Persistencia      | Archivos CSV en `bd/`                           |
| Plataforma        | Web (navegador)                                 |

No se incluyen credenciales ni tokens en el repositorio.
