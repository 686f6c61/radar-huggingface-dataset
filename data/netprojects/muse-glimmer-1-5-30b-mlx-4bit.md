# netprojects/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse Glimmer 1.5 30B es un modelo denso de 30.000 millones de parámetros desarrollado por Meta Superintelligence Labs, orientado a programación y tareas de agente, con razonamiento ajustable y una ventana de contexto de hasta 1 millón de tokens. Esta ficha corresponde a la conversión a MLX en 4 bits publicada por NetProjects, pensada para ejecutarse en Apple Silicon (Mac con chip M-series) mediante la librería `mlx-vlm`.

La particularidad de este build es que no re-cuantiza: parte de los pesos INT4 que Meta entrenó específicamente para uso en 4 bits (destilación con conciencia de cuantización) y los reempaqueta en el formato nativo de MLX sin redondear de nuevo, con escalas almacenadas en bfloat16. El resultado ocupa 16,5 GB frente a los 19,5 GB de una conversión 4-bit convencional, y mantiene una fidelidad al modelo BF16 de origen (KL 0,133) ligeramente mejor que la de una cuantización estándar (KL 0,142).

Es relevante porque permite ejecutar un modelo de 30B con capacidades de visión y tool calling en equipos de consumo con 32 GB o 48 GB de memoria unificada, algo imposible con los pesos en precisión completa, y con una pérdida de calidad medida y documentada por el autor del build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse Glimmer 1.5; detalles internos no disponibles) |
| Parametros totales | 30B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 4-bit (pesos INT4 de Meta reempaquetados a MLX, escalas en bfloat16); existe build 8-bit del mismo autor |
| Idiomas soportados | No disponible (la model card menciona evaluación sobre "otros idiomas", sin listado) |
| Licencia | Apache 2.0, con Usage Policy adicional de Meta |
| Formato de pesos | safetensors en formato MLX; librería mlx / mlx-vlm |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 es un modelo denso de 30B parámetros de Meta Superintelligence Labs. La model card del build MLX no detalla la arquitectura interna (número de capas, atención, etc.), pero sí confirma que es denso, multimodal (entrada de imagen y texto) y que soporta razonamiento ajustable mediante el parámetro `reasoning_effort` con cuatro niveles: `low`, `medium`, `high` y `xhigh` (por defecto). El modelo escribe primero su razonamiento privado (etiquetas think) y después la respuesta, por lo que a niveles altos conviene ampliar `max_tokens`.

El entrenamiento original incluyó destilación con conciencia de cuantización: Meta entrenó los pesos directamente para operar en INT4, de modo que la versión 4-bit no es una compresión posterior sino el resultado de un proceso de entrenamiento específico. Meta desaconseja re-cuantizar a grupos más pequeños porque el re-redondeo degrada la precisión. Este build de NetProjects respeta esa recomendación: cada código de peso 4-bit y 8-bit es idéntico al de la release INT4 de Meta, solo reempaquetado al formato MLX. La versión 1.5 cambia además el orden de lectura de las posiciones de imagen respecto a 1.0, lo que exige una versión concreta de `mlx-vlm` (commit `fe418e09`) para procesar imágenes correctamente.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (`low`, `medium`, `high`, `xhigh`) y razonamiento privado previo a la respuesta.
- Generación de código: el modelo está orientado explícitamente a programación y trabajo de agente.
- Matemáticas: evaluado con GSM8K (48/50 aciertos en 50 preguntas con decodificación greedy).
- Visión: entrada de imagen y texto (`image-text-to-text`), con soporte en `mlx-vlm` para preguntas sobre capturas de pantalla, documentos, etc.
- Tool calling / function calling: etiquetado y verificado en los tests del build.
- Capacidades de agente y razonamiento multi-paso, con contexto de hasta 1M tokens.
- Multilingüe: la evaluación de fidelidad incluyó texto en otros idiomas además de inglés, pero no hay listado oficial de idiomas soportados.
- Servidor compatible con OpenAI incluido en `mlx-vlm` (`python -m mlx_vlm server`).

## Casos de uso

- Asistente de programación local en Mac: con 16,5 GB de pesos cabe en un Mac de 32 GB y permite autocompletado, refactorización y explicación de código sin conexión, usando `reasoning_effort="low"` para respuestas rápidas o `high` para depuración compleja.
- Análisis de capturas de pantalla y errores: el modelo acepta imágenes y puede responder preguntas como "¿qué error muestra esta captura?", útil para soporte técnico o triaje de incidencias con evidencia visual.
- Agentes con tool calling en flujos multi-paso: integrado vía el servidor OpenAI-compatible de `mlx-vlm`, puede orquestar llamadas a funciones en pipelines locales de automatización (consulta de APIs, manipulación de ficheros) sin depender de la nube.
- Procesamiento de repositorios y documentación extensa: la ventana de 1M tokens permite cargar ficheros completos o varios documentos y hacer preguntas cruzadas sobre ellos en un único contexto.
- Razonamiento matemático y resolución de problemas: con GSM8K en 48/50 y modo de razonamiento ajustable, es adecuado para tutoría o verificación de cálculos en local.
- Prototipado de asistentes conversacionales privados: al ejecutarse íntegramente en Apple Silicon con licencia Apache 2.0, sirve para demos y productos internos donde los datos no pueden salir del dispositivo.
- Evaluación e investigación de cuantización: el build documenta métricas de fidelidad (KL, coincidencia de siguiente token) frente al BF16, lo que lo convierte en una referencia útil para estudiar el impacto de INT4 nativo frente a cuantización posterior.

## Benchmarks y rendimiento

Datos publicados por el autor del build (medidos en un MacBook Pro M5 Max de 128 GB el 19 de diciembre de 2026; "full precision" es la release BF16 de Meta ejecutada en MLX, comparada sobre 13.845 posiciones de token de texto con formato de chat que incluye prosa, código, matemáticas y otros idiomas):

| Build | Tamano | Coincidencia de siguiente token vs BF16 | KL vs BF16 | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|
| 4-bit, pesos INT4 de Meta (este build) | 16,5 GB | 84,4% | 0,133 | 48/50 | 17,9 GB |
| 8-bit | 33,4 GB | 97,1% | 0,011 | 48/50 | 34,6 GB |

GSM8K se ejecutó con decodificación greedy y respuesta directa, sin razonamiento privado. No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, etc.).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,9 GB de pico medidos para el build 4-bit; 34,6 GB para el 8-bit.
- Recomendación del autor: Mac de 32 GB o 48 GB para el build 4-bit; Mac de 64 GB o más para el 8-bit.
- Solo Apple Silicon: el formato MLX y la librería `mlx-vlm` están diseñados para chips M-series; no hay soporte para GPU NVIDIA/AMD en este build.
- Despliegue: `mlx-vlm` (Python) con `load`/`generate`, o servidor OpenAI-compatible mediante `python -m mlx_vlm server --model netprojects/Muse-Glimmer-1.5-30B-MLX-4bit --port 8000`.
- Dependencias: `mlx-vlm` en el commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf` (necesario por el nuevo orden de posiciones de imagen de la versión 1.5), más `torch` y `torchvision` solo para el procesador de imagen.
- Latencia y throughput: no disponibles (no se publican cifras de tokens por segundo en la información proporcionada).
- Parámetros de muestreo recomendados por Meta: temperatura 1.0, top-p 0.95, top-k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit (este build) | 30B denso | Hasta 1M | MLX, Apple Silicon | Apache 2.0 + Usage Policy | 16,5 GB; KL 0,133 vs BF16; GSM8K 48/50 |
| Muse-Glimmer-1.5-30B-MLX-8bit (mismo autor) | 30B denso | Hasta 1M | MLX, Apple Silicon | Apache 2.0 + Usage Policy | 33,4 GB; KL 0,011; requiere 64 GB+ |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (base) | 30B denso | Hasta 1M | Pesos INT4 originales de Meta | Apache 2.0 + Usage Policy | Modelo base del que deriva este repack |
| Modelos comparables de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- El build 4-bit pierde fidelidad frente al BF16: solo el 84,4% de las posiciones de token coinciden con el modelo completo, y el KL de 0,133 es notablemente superior al 0,011 del build 8-bit. Para tareas sensibles a la precisión conviene el 8-bit si la memoria lo permite.
- Meta desaconseja re-cuantizar estos pesos a grupos más pequeños: el re-redondeo adicional degrada la precisión.
- El modelo emite razonamiento privado (etiquetas think) antes de responder; con `reasoning_effort` alto o `xhigh` hay que asignar un `max_tokens` amplio o la respuesta final puede quedar truncada.
- La versión 1.5 cambia el orden de lectura de posiciones de imagen respecto a 1.0; usar una versión de `mlx-vlm` anterior al commit indicado puede producir resultados incorrectos con imágenes.
- Licencia Apache 2.0 con una Usage Policy adicional de Meta que debe revisarse antes de uso comercial o despliegue en producción.
- Restricción de plataforma: solo Apple Silicon vía MLX; no es desplegable en GPUs NVIDIA con vLLM, llama.cpp ni TGI en este formato.
- No hay listado oficial de idiomas soportados ni datos de sesgos publicados en la información disponible.
- Riesgo de alucinación no cuantificado en la documentación disponible; como cualquier LLM, requiere verificación en tareas factuales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 19 de diciembre de 2026; es un build de terceros (NetProjects), no afiliado a Meta.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 8-bit del mismo autor: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio de mlx-vlm (versión requerida): https://github.com/Blaizzy/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- NetProjects: https://netprojects.com/
