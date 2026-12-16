# wshobson/Boole-4B

## Resumen

Boole-4B es un modelo de decisión textual de 4.200 millones de parámetros desarrollado por wshobson, obtenido mediante un ajuste completo (fine-tune de todos los pesos, sin adaptadores) del modelo base Qwen/Qwen3.5-4B. A diferencia de un modelo generativo, Boole-4B no escribe texto: recibe un estado (texto libre o un valor JSON) junto con una o varias preguntas tipadas sobre ese estado y devuelve, en un único forward pass, una distribución de probabilidad sobre todas las respuestas permitidas de cada pregunta.

El modelo soporta tres tipos de pregunta: `choice` (clasificación en clases definidas en la petición, sin entrenamiento adicional), `noul` (comprobación binaria sí/no con probabilidad) y `score` (valoración en una escala ordinal cuyos niveles se describen en la propia petición). Admite preguntas de hasta 32.768 tokens y hasta 255 opciones en una misma pregunta, con probabilidades calibradas por tipo de pregunta mediante una temperatura ajustada en validación.

Su relevancia radica en que convierte tareas de clasificación zero-shot, enrutamiento, filtrado y selección de herramientas en una única pasada de inferencia con salida probabilística calibrada, sin necesidad de entrenamiento por tarea. La licencia es Apache-2.0 y el modelo está publicado en Hugging Face con código de inferencia propio en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (capas de atención completa con atención bidireccional); detalles internos de la arquitectura base no disponibles |
| Parámetros totales | 4.205.751.296 (4,2 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (pregunta más larga soportada) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16, unos 8 GB) |
| Idiomas soportados | Inglés (entrenado mayoritariamente con texto en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); requiere código de inferencia propio en `inference/` |

## Arquitectura y entrenamiento

Boole-4B es un fine-tune de pesos completos de Qwen/Qwen3.5-4B (solo pesos de texto), sin adaptadores. La innovación clave está en el mecanismo de decisión: cada pregunta se transforma en un prompt que contiene el estado, las instrucciones y las opciones, cada una asociada a un símbolo de un solo token; el modelo ejecuta un único forward pass y las puntuaciones de esos símbolos en la última posición se convierten en probabilidades. Las puntuaciones se calculan en float32, porque en bfloat16 el redondeo hace que los empates exactos entre opciones sean frecuentes. El modelo fue entrenado con atención bidireccional en sus capas de atención completa, de modo que cada posición lee todo el prompt; por eso un runtime causal estándar no lo sirve correctamente.

Los datos de entrenamiento provienen de 497 fuentes públicas con licencias que permiten uso comercial (listadas en `data-card.csv`), con un conjunto principal de unas 590.000 filas: aproximadamente la mitad son filas generales de decisión tipada de corpus públicos y la otra mitad son filas en los formatos de petición de los benchmarks del Public Decision Index. Para las filas Choice y Noul, la mitad de cada objetivo es la etiqueta gold y la otra mitad la probabilidad que asigna un modelo profesor (Perplexity Decider v1.3 27B, licencia Apache-2.0); las filas Score usan solo la etiqueta gold. El entrenamiento consistió en una pasada con tasa de aprendizaje 3e-6, pesos maestros en 32 bits, forward en bfloat16 y atención bidireccional. La calibración de probabilidades se realiza con una temperatura por tipo de pregunta ajustada sobre filas de validación y almacenada en `calibration.json`. El repositorio incluye `boole_training.json`, que registra la configuración de atención bidireccional y precisión de las puntuaciones, y que el código de inferencia lee.

## Capacidades

- Clasificación zero-shot: asigna un texto o registro a clases definidas en la propia petición, sin entrenamiento previo.
- Comprobaciones booleanas con probabilidad (`noul`): útil para enrutamiento, filtrado y reglas de guarda.
- Selección entre opciones (`choice`): elegir una herramienta, intención o documento de una lista de hasta 255 opciones.
- Valoración ordinal (`score`): puntuar un texto en una escala cuyos niveles se describen en la petición, devolviendo la media del nivel, las probabilidades por nivel y la confianza.
- Procesamiento por lotes: varias preguntas sobre un mismo estado se ejecutan como un único lote.
- Contexto largo: preguntas de hasta 32.768 tokens.
- Salida probabilística calibrada por tipo de pregunta.
- No es un modelo de chat: no genera texto ni explica sus respuestas.
- No soporta tool calling en el sentido de invocar funciones; su uso es seleccionar entre opciones o herramientas predefinidas.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo clasifica cada mensaje en categorías definidas en la petición (facturación, envío, otros) y añade comprobaciones booleanas como urgencia, todo en un único forward pass con probabilidades calibradas que permiten fijar umbrales de derivación a agentes humanos.
- Filtrado y reglas de guarda en pipelines de contenido: comprobaciones sí/no con probabilidad (`noul`) para decidir si un texto cumple una política antes de publicarlo o procesarlo, usando la probabilidad devuelta como umbral configurable.
- Selección de herramientas o intenciones en asistentes: dado un mensaje del usuario y una lista de herramientas o intenciones descritas en la petición, el modelo devuelve la opción más probable y su distribución completa, lo que permite al orquestador decidir o pedir aclaración cuando la confianza es baja.
- Moderación y priorización de colas: puntuación ordinal (`score`) de la gravedad o el tono de un mensaje en niveles descritos en la petición, con media y probabilidades por nivel para ordenar colas de revisión.
- Clasificación de registros estructurados: al aceptar estados en formato JSON, puede etiquetar registros de bases de datos o eventos de sistemas sin preprocesado adicional, definiendo las clases en la propia consulta.
- Extracción de señales para analítica: ejecutar varias preguntas tipadas sobre un mismo documento (tema, urgencia, sentimiento en escala) en un solo lote para enriquecer datos de forma consistente y con probabilidades auditables.
- Evaluación de candidatos o documentos contra criterios: usar el tipo `choice` con descripciones detalladas por opción para tareas de comparación o asignación de categorías en procesos de revisión documental.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Public Decision Index, edición 0.3, ejecución completa | 66,27 |
| Puntuación completa del tablero (tests privados) | No medida todavía |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8 GB en bfloat16 para los pesos (4,2 mil millones de parámetros); el cálculo de puntuaciones se hace en float32, por lo que conviene reservar margen adicional para activaciones y contexto largo.
- GPU recomendadas: el autor indica un dispositivo CUDA; no se especifican modelos concretos. Por tamaño, cabe en GPU de consumo con 16 GB o más (por ejemplo, RTX 4090) y en GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 16 GB o más de VRAM en bfloat16; no se han publicado requisitos oficiales por modelo de GPU.
- Opciones de despliegue: el modelo requiere el código de inferencia propio del repositorio (`inference/`, clase `Boole`). No se proporcionan builds para vLLM, llama.cpp, GGUF ni Ollama, y el autor advierte de que esos runtimes causales darían peores respuestas porque el modelo se entrenó con atención bidireccional.
- Dependencias del run publicado: Python 3.12, `torch` 2.14.1, `transformers` 5.19.0 y `flash-linear-attention` 0.6.1. Sin `flash-linear-attention` el modelo funciona con rutinas más lentas y resultados ligeramente distintos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a alternativas de la misma categoría (modelos de decisión textual con salida probabilística). Como referencia estructural, el propio autor cita Perplexity Decider v1.3 27B como modelo profesor utilizado en el entrenamiento, con licencia Apache-2.0, pero no se ofrecen resultados comparativos de rendimiento entre ambos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Boole-4B | 4,2 B | 32.768 tokens | Apache-2.0 | Modelo de decisión tipada, salida probabilística, sin generación de texto |
| Perplexity Decider v1.3 27B | 27 B (según nombre) | No disponible | Apache-2.0 | Usado como profesor en el entrenamiento de Boole-4B; sin comparativa publicada |
| Qwen/Qwen3.5-4B | 4 B (base) | No disponible | No disponible en la información | Modelo base del fine-tune; generativo, no especializado en decisiones tipadas |

## Limitaciones y advertencias

- No es un modelo de chat ni genera texto: no explica sus respuestas y no debe usarse con llamadas `generate` estándar, porque no devuelve las respuestas del modelo.
- Las salidas son probabilidades y pueden ser erróneas; el autor advierte explícitamente de no usarlo en solitario para decisiones sobre salud, dinero, situación legal o seguridad de las personas.
- Entrenado mayoritariamente con texto en inglés; el rendimiento en otros idiomas no está garantizado.
- Requiere atención bidireccional: los runtimes causales (vLLM, llama.cpp, GGUF, Ollama) darían respuestas peores y no se ofrecen builds para ellos.
- Las puntuaciones deben calcularse en float32; en bfloat16 los empates exactos entre opciones se vuelven frecuentes.
- Dependencia de código de inferencia propio incluido en el repositorio, con versiones concretas de Python, torch, transformers y flash-linear-attention; sin esta última los resultados pueden variar ligeramente.
- La puntuación completa del tablero en tests privados no se ha medido todavía, por lo que la evaluación pública es parcial.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de las 497 fuentes de datos de entrenamiento listadas en `data-card.csv` si se requiere trazabilidad completa.
- Modelo en primera versión pública, con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/wshobson/Boole-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ficha de datos de entrenamiento (referenciada en la model card): `data-card.csv` en el repositorio de Hugging Face
- Código de inferencia (referenciado en la model card): carpeta `inference/` del repositorio de Hugging Face
