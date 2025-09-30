# EcConsultores Ecuador 🏛️

**Sistema Inteligente de Consulta Legal para Ecuador**

EcConsultores Ecuador es un asistente legal basado en inteligencia artificial que proporciona consultas especializadas sobre la Constitución del Ecuador y el Código Orgánico Integral Penal (COIP). Utiliza tecnología RAG (Retrieval-Augmented Generation) para ofrecer respuestas precisas y fundamentadas en el marco legal ecuatoriano.

## 🎯 Características Principales

- **Consultas Especializadas**: Respuestas expertas sobre legislación ecuatoriana
- **Base de Conocimiento Actualizada**: Incluye la Constitución del Ecuador y COIP actualizado (febrero 2021)
- **Procesamiento en Español**: Optimizado para consultas y respuestas en español
- **Tecnología RAG**: Combina recuperación de información con generación de respuestas contextualizadas
- **Interfaz Web Intuitiva**: Desarrollada con Streamlit para facilidad de uso
- **Modelo Local**: Utiliza Mistral 7B para garantizar privacidad y control total

## 🏗️ Arquitectura del Sistema

```
EcConsultores Ecuador
├── Frontend (Streamlit)
├── RAG Pipeline
│   ├── Retrieval System (ChromaDB)
│   ├── Embedding Model (multilingual-e5-base)
│   └── LLM (Mistral 7B Instruct)
└── Base de Conocimiento
    ├── Constitución del Ecuador
    └── COIP (Código Orgánico Integral Penal)
```

## 📋 Requisitos Previos

- Python 3.11 o superior
- Poetry (gestor de dependencias)
- 8GB+ RAM (recomendado para el modelo LLM)
- 10GB+ espacio en disco

## 🚀 Instalación

### 1. Clonar el Repositorio

```bash
git clone <repository-url>
cd llm-retriver
```

### 2. Instalar Dependencias

```bash
poetry install
```

### 3. Activar el Entorno Virtual

```bash
poetry env activate
```

### 4. Verificar el Modelo

Asegúrese de que el modelo `mistral-7b-instruct-v0.2.Q5_K_M.gguf` esté presente en la carpeta `models/`.

## 💻 Uso

### Interfaz Web (Recomendado)

```bash
streamlit run streamlit_app.py
```

Acceda a la aplicación en: `http://localhost:8501`

### Línea de Comandos

```bash
python src/main.py
```

## 📚 Documentos Incluidos

| Documento                | Descripción                              | Fecha        |
| ------------------------ | ---------------------------------------- | ------------ |
| `mesicic4_ecu_const.pdf` | Constitución de la República del Ecuador | Vigente      |
| `COIP_act_feb-2021.pdf`  | Código Orgánico Integral Penal           | Febrero 2021 |

## 🔧 Configuración Avanzada

### Parámetros del Modelo LLM

```python
llm = LlamaCPP(
    model_path=str(model_path),
    temperature=0.1,        # Creatividad de respuestas
    max_new_tokens=512,     # Longitud máxima de respuesta
    context_window=4096,    # Ventana de contexto
)
```

### Modelo de Embeddings

- **Modelo**: `intfloat/multilingual-e5-base`
- **Optimizado para**: Textos multilingües con énfasis en español
- **Dimensiones**: 768

## 📊 Base de Datos Vectorial

El sistema utiliza ChromaDB como base de datos vectorial persistente para almacenar y recuperar fragmentos de documentos legales de manera eficiente.

### Estructura de Almacenamiento

```
chroma/
├── chroma.sqlite3              # Metadatos
└── [collection-id]/           # Embeddings vectoriales
    ├── data_level0.bin
    ├── header.bin
    ├── length.bin
    └── link_lists.bin
```

## 🎮 Ejemplos de Uso

### Consultas Típicas

```
"¿Qué establece la Constitución sobre el derecho al trabajo?"
"¿Cuáles son las penas por delitos contra la propiedad según el COIP?"
"¿Qué derechos fundamentales garantiza la Constitución ecuatoriana?"
"¿Cómo se define el femicidio en el COIP?"
```

### Formato de Respuesta

El sistema proporciona respuestas que incluyen:

- Respuesta directa a la consulta
- Citas de artículos relevantes
- Contexto legal adicional cuando es pertinente

## 🧪 Estructura del Proyecto

```
llm-retriver/
├── docs/                      # Documentos legales fuente
├── models/                    # Modelo LLM local
├── src/                       # Código fuente principal
│   ├── main.py               # Script de línea de comandos
│   └── rag_pipeline.py       # Pipeline RAG principal
├── chroma/                   # Base de datos vectorial
├── tests/                    # Pruebas unitarias
├── streamlit_app.py          # Aplicación web
├── pyproject.toml            # Configuración del proyecto
└── README.md                 # Este archivo
```

## 🛠️ Desarrollo y Contribución

### Agregar Nuevos Documentos

1. Coloque los archivos PDF en la carpeta `docs/`
2. Elimine la carpeta `chroma/` para forzar la reindexación
3. Ejecute la aplicación para crear el nuevo índice

### Personalizar el Sistema Prompt

Modifique el prompt del sistema en `streamlit_app.py`:

```python
system_prompt="Eres un asistente legal experto en la Constitución y leyes del Ecuador..."
```

## 📈 Rendimiento

- **Tiempo de Respuesta**: 5-15 segundos (dependiente del hardware)
- **Precisión**: Alta precisión en consultas sobre documentos indexados
- **Memoria**: ~4-6GB RAM en uso durante operación

## ⚖️ Limitaciones y Consideraciones Legales

### Limitaciones Técnicas

- Las respuestas se basan únicamente en los documentos indexados
- La calidad depende de la versión y actualización de los documentos fuente
- Requiere hardware considerable para funcionamiento óptimo

### Aviso Legal

⚠️ **IMPORTANTE**: EcConsultores Ecuador es una herramienta de asistencia informativa. No constituye asesoría legal profesional. Para casos legales específicos, siempre consulte con un abogado calificado.

## 🔄 Versiones y Actualización

- **Versión Actual**: 0.1.0
- **Estado**: En desarrollo activo
- **Próximas Mejoras**:
  - Integración de más códigos legales
  - Mejoras en la interfaz de usuario
  - Optimización de rendimiento

## 👨‍💻 Autor

**Giovanni Poveda**  
Email: giovannipoveda51@gmail.com

## 📄 Licencia

Este proyecto está bajo desarrollo. Consulte el archivo de licencia para más detalles.

## 🤝 Soporte y Contacto

Para reportar bugs, solicitar características o hacer preguntas:

- Crear un issue en el repositorio
- Contactar directamente al autor

---

_EcConsultores Ecuador - Democratizando el acceso a la información legal mediante inteligencia artificial_ 🇪🇨
