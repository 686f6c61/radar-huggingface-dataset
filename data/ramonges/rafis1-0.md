# ramonges/rafis1.0

## Resumen

Rafis 1.0 no es un modelo de lenguaje en el sentido habitual, sino una aplicación autocontenida para generar presentaciones de PowerPoint editables a partir de notas, datos y una plantilla corporativa. La desarrolla el usuario de Hugging Face ramonges y se publica bajo licencia MIT, con etiquetas que la describen como herramienta de presentaciones, decisión por árbol y de inferencia local.

El componente que sí es un modelo es un árbol de decisión muy pequeño entrenado sobre 4.000 vectores de características sintéticos, que predice qué tipo de diapositiva usar: sección, narrativa, gráfico o tabla. La generación de texto corre a cargo de pesos descargados aparte, en concreto Qwen3-4B-Instruct-2507 en cuantización de 4 bits (unos 2,3 GB) en el flujo para Mac con Apple silicon; en la versión de Windows se emplea Ollama. La aplicación no expone ningún endpoint de inferencia alojado.

Su relevancia es práctica más que de investigación: permite trabajar de forma offline con notas y documentos, exportar `.pptx` editable y, de forma opcional, integrar un lector de PDF, herramientas de SEC y Keynote. El modelo de generación subyacente y el árbol de decisión son piezas externas o de escala muy reducida, de modo que las métricas de este repositorio no describen un LLM propio.

## Especificaciones técnicas

| Parametros | Valor |
|---|---|
| Arquitectura | Árbol de decisión (layout) + LLM externo Qwen3-4B-Instruct-2507 para la generación de texto |
| Parametros totales | No disponible para el árbol de decisión; el LLM auxiliar tiene 4B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX, en Mac); otras cuantizaciones vía Ollama en Windows |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | JSON para el árbol (`src/model.json`) y safetensors del LLM auxiliar; la aplicación se distribuye como HTML y scripts (`Start Rafis.command`, `Start Rafis.cmd`) |

## Arquitectura y entrenamiento

El único modelo propio del repositorio es un árbol de decisión entrenado sobre 4.000 vectores de características sintéticos que clasifica el tipo de diapositiva (sección, narrativa, gráfico o tabla). Se distribuye como fichero JSON y se ejecuta localmente sin servicio ni API.

La parte generativa no forma parte del bundle: se descarga como Qwen3-4B-Instruct-2507 en formato MLX de 4 bits en macOS, o se invoca a través de Ollama en Windows. No hay información disponible sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas específicas de este proyecto.

## Capacidades

- Generación de presentaciones PowerPoint (`pptx`) editables a partir de notas y datos.
- Exportación directa a `.pptx` desde la interfaz web y la aplicación de escritorio.
- Importación opcional de plantillas corporativas de PowerPoint.
- Generación de gráficos editables a partir de valores textuales en formato `Etiqueta | valor`.
- Inserción automática de tablas y secciones según el árbol de decisión de layout.
- Modo offline con notas y documentos compatibles.
- Integración en escritorio con lector de PDF, herramientas de SEC y conexión con Keynote.
- Botones "Autonomous" para explorar fuentes antes de generar (requiere escritorio).
- Interfaz en inglés.

## Casos de uso

- Generación rápida de decks desde notas: un usuario pega apuntes separados por líneas en blanco y la aplicación produce un `.pptx` editable, apto para borradores iniciales sin conexión.
- Adaptación a plantilla corporativa: al seleccionar "Use a company PowerPoint", el modelo de layout asigna secciones, narrativa, gráficos y tablas respetando el diseño cargado.
- Visualización de datos puntuales: la detección automática de gráficos permite convertir tablas simples (`North | 45`) en gráficos editables en PowerPoint.
- Presentaciones en entornos sin red: la versión HTML de un solo archivo funciona offline con notas y documentos compatibles, útil en entornos de consultoría o administración pública con restricciones de red.
- Integración con Keynote en Mac: la aplicación de escritorio puede complementar la edición de la presentación exportada en keynotes para equipos que trabajan en macOS.
- Extracción rápida de cifras financieras: el lector de PDF y las herramientas de SEC en escritorio permiten incorporar datos de informes a las notas de origen, revisadas posteriormente por el usuario.
- Borradores para equipos comerciales: los botones "Autonomous" pueden generar variantes preliminares de un mismo mensaje antes de que el equipo refine el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El árbol de decisión se evalúa según el autor sobre vectores sintéticos, sin que se reporten métricas de accuracy ni de comparación con alternativas.

## Requisitos de hardware

- Espacio en disco: al menos 6 GB libres en Mac (unos 2,3 GB de pesos de Qwen3-4B-Instruct-2507 en 4 bits más el entorno Python).
- Memoria unificada: el LLM auxiliar de 4B en 4 bits suele caber en Mac con Apple silicon con un mínimo práctico de 8 GB de RAM.
- En Windows x64, la versión preview requiere PowerShell y WinGet y emplea Ollama para la parte generativa.
- Despliegue: aplicación de escritorio lokal vía `Start Rafis.command` (Mac) o `Start Rafis.cmd` (Windows); versión web de un solo HTML para Chrome.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Enfoque | Modelo propio | Licencia | Despliegue |
|---|---|---|---|---|
| Rafis 1.0 | Generador de `.pptx` con layout basado en árbol de decisión | Árbol mínimo + Qwen3-4B externo | MIT | Local, HTML + escritorio |
| Markdown a PowerPoint (herramientas genéricas) | Conversión determinista | No | Variable | Local o web |
| Generadores de presentaciones SaaS | Plantillas + LLM alojado | Depende del producto | Comercial | Nube |
| Herramientas con `python-pptx` | Scripts manuales | No | MIT/BSD | Local |

Comparativa de modelos LLM subyacentes: Qwen3-4B-Instruct-2507 es el modelo de facto en este flujo y tiene sus propios benchmarks publicados por Qwen, no por este repositorio. No hay datos propios de Rafis 1.0 para comparar.

## Limitaciones y advertencias

- No es un LLM: el componente "modelo" del paquete es un árbol de decisión sobre vectores sintéticos; la calidad del texto depende del LLM auxiliar (Qwen3-4B) y no debe evaluarse como si fuera propio.
- Solo inglés: la interfaz y las plantillas asumen contenido en inglés.
- La instalación de Windows no ha sido probada en una máquina Windows según el autor.
- La investigación en línea envía los términos del tema a servicios externos: debe mantenerse desactivada para asuntos confidenciales.
- Riesgo de errores en cifras financieras, citas y formato: el autor advierte explícitamente de que se revisen antes de compartir.
- Guardar antes de cerrar la pestaña: la versión HTML no garantiza persistencia del trabajo.
- Licencia MIT sin restricciones comerciales declaradas, pero el LLM auxiliar Qwen3-4B conserva sus propios términos, que el usuario debe respetar.
- Sin pipeline definido en el Hub ni endpoint de inferencia: la integración en producción requeriría empaquetar la aplicación y añadir un proveedor de LLM propio.

## Enlaces

- Repositorio: https://huggingface.co/ramonges/rafis1.0
- Fichero HTML de la aplicación: https://huggingface.co/ramonges/rafis1.0/resolve/main/Rafis-1.0/Rafis.html?download=true
- Carpeta de la aplicación: https://huggingface.co/ramonges/rafis1.0/tree/main/Rafis-1.0
- Modelo de layout (JSON): https://huggingface.co/ramonges/rafis1.0/blob/main/Rafis-1.0/src/model.json
- Notas completas de instalación: https://huggingface.co/ramonges/rafis1.0/blob/main/Rafis-1.0/README.md
- Pesos del LLM auxiliar: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
