# 🎓 Trainees API + CLI

API REST para la **gestión de aprendices**, construida con **FastAPI** 🚀 y **MongoDB** 🍃, desplegada en **Render** ☁️, junto con una **interfaz de consola (CLI)** 💻 que consume la API.

🌐 **API en producción:** https://t1-fastapi-jk1f.onrender.com
📖 **Documentación interactiva (Swagger):** https://t1-fastapi-jk1f.onrender.com/docs

---

## 📋 Tabla de contenido

- [✨ Qué se ha hecho](#-qué-se-ha-hecho)
- [🛠️ Tecnologías](#️-tecnologías)
- [📁 Estructura del proyecto](#-estructura-del-proyecto)
- [⚙️ Instalación](#️-instalación)
- [▶️ Ejecutar la API en local](#️-ejecutar-la-api-en-local)
- [💻 Usar el CLI](#-usar-el-cli)
- [🔗 Endpoints](#-endpoints)
- [🧾 Campos del aprendiz](#-campos-del-aprendiz)
- [☁️ Despliegue en Render](#️-despliegue-en-render)
- [🐞 Problemas encontrados y cómo se resolvieron](#-problemas-encontrados-y-cómo-se-resolvieron)
- [👩‍💻 Autora](#-autora)

---

## ✨ Qué se ha hecho

- ✅ API REST con **FastAPI** y operaciones **CRUD** completas sobre aprendices.
- ✅ Validación de datos con **Pydantic** (incluido el correo con `EmailStr`).
- ✅ Conexión a una base de datos **MongoDB** con **PyMongo**.
- ✅ Despliegue de la API en **Render** desde GitHub.
- ✅ Interfaz de consola (`views.py`) con menú interactivo para consumir la API con **requests**.
- ✅ Manejo de errores en el CLI: tiempo de espera agotado, falta de conexión y respuestas de error de la API.
- ✅ Documentación del proyecto en este README.

---

## 🛠️ Tecnologías

| Tecnología | Uso |
|------------|-----|
| 🐍 Python | Lenguaje principal |
| ⚡ FastAPI | Framework de la API |
| 🦄 Uvicorn | Servidor ASGI |
| 🧩 Pydantic + `email-validator` | Modelos y validación de datos |
| 🍃 PyMongo | Conexión con MongoDB |
| 🌍 Requests | Consumo de la API desde el CLI |
| ☁️ Render | Hosting de la API |

---

## 📁 Estructura del proyecto

```
.
├── src/
│   ├── main.py              # 🚪 Punto de entrada de la API
│   ├── models/
│   │   ├── database.py      # 🍃 Conexión a MongoDB (lee MONGO_URL del entorno)
│   │   └── models.py        # 🧩 Modelos Pydantic (TraineeModel, TraineeUpdateModel)
│   ├── templates/
│   │   └── controllers.py   # 🎮 Lógica de cada operación
│   └── views/
│       └── views.py         # 💻 Interfaz de consola (CLI)
├── test/
│   └── test_main.py
├── requeriments.txt         # 📦 Dependencias
└── README.md                # 📖 Este archivo
```

---

## ⚙️ Instalación

1. 📥 Clona el repositorio:
   ```bash
   git clone https://github.com/Mapu0825/t1_pyfastApi.git
   cd t1_pyfastApi
   ```
2. 🧪 Crea y activa un entorno virtual:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux / macOS
   source .venv/bin/activate
   ```
3. 📦 Instala las dependencias:
   ```bash
   pip install -r requeriments.txt
   ```

---

## ▶️ Ejecutar la API en local

Primero define la variable de entorno con tu cadena de conexión de MongoDB:

```bash
# Windows (PowerShell)
$env:MONGO_URL = "mongodb+srv://USUARIO:CONTRASEÑA@cluster0.xxxxx.mongodb.net/"
# Linux / macOS
export MONGO_URL="mongodb+srv://USUARIO:CONTRASEÑA@cluster0.xxxxx.mongodb.net/"
```

> 🔐 Si la contraseña tiene caracteres especiales (`@ : / ?`), codifícalos (por ejemplo `@` → `%40`). Nunca subas la URI a GitHub.

Luego inicia el servidor:

```bash
uvicorn src.main:app --reload
```

La API quedará disponible en http://127.0.0.1:8000 y su documentación en http://127.0.0.1:8000/docs 🎉

---

## 💻 Usar el CLI

```bash
python src/views/views.py
```

> ⏳ **Ojo:** la API está en el plan gratuito de Render. Si lleva un rato sin uso, la primera petición puede tardar hasta un minuto en responder mientras el servicio "despierta".

### 🧭 Menú

| Opción | Acción |
|--------|--------|
| 1️⃣ | 📋 Listar todos los aprendices |
| 2️⃣ | 🔍 Buscar aprendiz por ID |
| 3️⃣ | ➕ Crear aprendiz |
| 4️⃣ | ✏️ Actualizar aprendiz |
| 5️⃣ | 🗑️ Eliminar aprendiz |
| 0️⃣ | 👋 Salir |

---

## 🔗 Endpoints

**Base URL:** `https://t1-fastapi-jk1f.onrender.com/trainees`

| Método | Ruta | Descripción |
|--------|------|-------------|
| 🟢 GET | `/trainees/` | Obtener todos los aprendices |
| 🟢 GET | `/trainees/{id}` | Obtener un aprendiz por ID |
| 🟡 POST | `/trainees/` | Registrar un nuevo aprendiz |
| 🔵 PUT | `/trainees/{id}` | Actualizar un aprendiz |
| 🔴 DELETE | `/trainees/{id}` | Eliminar un aprendiz |

---

## 🧾 Campos del aprendiz

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `document` | texto | 🪪 Documento de identidad |
| `firstname` | texto | 🙋 Nombres |
| `lastname` | texto | 🙋 Apellidos |
| `email` | email | 📧 Correo electrónico |
| `age` | entero | 🎂 Edad |
| `program` | texto | 📚 Programa de formación |
| `record_number` | entero | 🔢 Número de ficha |

---

## ☁️ Despliegue en Render

- 🔨 **Build Command:** `pip install -r requeriments.txt`
- 🚀 **Start Command:** `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
- 🔐 **Variables de entorno:** en **Environment** de Render crea `MONGO_URL` con la cadena de conexión real de MongoDB (con la contraseña verdadera, sin `< >`). No se sube a GitHub.
- 🌐 **MongoDB Atlas → Network Access:** agrega `0.0.0.0/0`, porque Render usa IPs dinámicas.

---

## 🐞 Problemas encontrados y cómo se resolvieron

| # | Problema | Solución |
|---|----------|----------|
| 1 | ❌ `Could not open requirements file: No such file or directory` | 📄 El archivo de dependencias no estaba en la raíz o tenía otro nombre. Se creó y se subió al repo, y el Build Command se ajustó a su nombre. |
| 2 | ❌ `ImportError: email-validator is not installed` | 📧 `EmailStr` necesita `email-validator`. Se agregó al archivo de dependencias. |
| 3 | ❌ `No matching distribution found for email-validation` | ✍️ El nombre del paquete estaba mal escrito. El correcto es `email-validator`. |
| 4 | ❌ `404 Not Found` desde el CLI | 🔗 La ruta correcta es `/trainees` (plural), no `/trainee`. Se corrigió la URL base. |
| 5 | ❌ `Server Error` al crear y consultar | 🔑 La URI de MongoDB tenía el placeholder `<db_password>`. Ahora se lee de la variable de entorno `MONGO_URL` con la contraseña real. |
| 6 | ❌ `500` al listar aprendices | 🔁 En `get_all_trainees` la variable del bucle pisaba la lista (`for trainees in ...`). Se renombró a `doc`. |
| 7 | ❌ `PUT` no actualizaba o fallaba | ✍️ En `TraineeUpdateModel` `firsname` estaba mal escrito y `program` era `int`. Se corrigió a `firstname` y `str`. |
| 8 | ❌ `500` con un ID inválido | 🆔 `ObjectId(id)` lanzaba excepción. Ahora se valida y responde `404`. |
| 9 | ❌ `ModuleNotFoundError: requests` en el CLI | 📦 Se agregó `requests` a `requeriments.txt`. |

---

## 👩‍💻 Autora

**Isabella Zzambrano** 💜 —[https://github.com/isabelita323/taller1_fastApi.git]