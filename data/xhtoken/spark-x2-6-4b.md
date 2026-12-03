# XHToken/Spark-X2.6-4B

## Resumen

Spark-X2.6-4B es un modelo de lenguaje compacto de 4.112.079.360 parámetros desarrollado por XHToken, orientado a despliegue en dispositivo (on-device) y a tareas de agente en el mundo real. Es la evolución del Spark-X2.5-4B y mantiene exactamente la misma arquitectura que su predecesor, de modo que todas las mejoras de capacidad provienen de un post-entrenamiento refinado. Se distribuye bajo licencia Apache 2.0 y soporta inglés y chino.

El modelo se presenta como la última generación de la familia Spark para despliegue local, con mejoras sustanciales en código, flujos agénticos, contexto largo, multilingüismo y razonamiento. Según el autor, alcanza rendimiento estado del arte entre modelos open source de tamaño similar y llega a igualar o superar a modelos de aproximadamente 9B parámetros en varios benchmarks.

Su rasgo diferencial es el control del presupuesto de razonamiento: tres niveles configurables (none, low, high) que permiten equilibrar calidad de razonamiento, latencia y coste de inferencia. El modelo está pensado para integrarse en runtimes locales como llama.cpp o LM Studio y para tareas de extracción estructurada, automatización de agentes y generación de código en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la arquitectura de Spark-X2.5-4B; sin más detalle en la información disponible) |
| Parámetros totales | 4.112.079.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor menciona mejoras en contexto largo, sin cifra concreta) |
| Tipos de cuantización | no disponible en la model card principal; existe repositorio GGUF (XHToken/Spark-X2.6-4B-GGUF) con ajustes documentados para LM Studio |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

Spark-X2.6-4B conserva exactamente la misma arquitectura que Spark-X2.5-4B, por lo que las ganancias de capacidad no provienen de cambios estructurales sino de un post-entrenamiento mejorado. El modelo base es XHToken/Spark-X2.6-4B-Base, sobre el que se aplica el post-entrenamiento que da lugar a esta versión conversacional. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica destacada es el presupuesto de razonamiento controlable con tres niveles (none, low, high). Los datos del autor muestran el compromiso entre calidad y longitud de salida: al pasar de high a low, el modelo de 4B pierde 1,7 puntos de media mientras reduce la longitud de salida un 22,0 %, frente a los 4,0 puntos y el 37,3 % del Spark-X2.6-1.7B. El modelo requiere código personalizado (`custom_code`) en la librería transformers y usa un chat template con parámetros como `enable_thinking` y `reasoning_effort`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con presupuesto controlable: niveles none, low y high mediante `chat_template_kwargs`.
- Codificación y tareas de ingeniería de software, con mejoras notables respecto a X2.5.
- Flujos agénticos: uso complejo de herramientas (tool use), planificación multi-paso y razonamiento multi-step.
- Contexto largo, con mejoras declaradas por el autor (sin cifra de ventana publicada).
- Capacidades matemáticas y de conocimiento general evaluadas en sus benchmarks.
- Extracción estructurada de campos cortos (IDs, etiquetas, JSON), con recomendación explícita de desactivar el thinking para estos casos.
- Integración con runtimes locales vía API compatible con OpenAI (llama.cpp, LM Studio, Cline).

## Casos de uso

- Agentes de código en IDE: integrado en Cline sobre un servidor local de llama.cpp con API compatible OpenAI, el modelo puede leer ficheros, proponer cambios multi-paso y ejecutar tool calls; para acciones simples se recomienda `reasoning_effort: low` y para cambios complejos `high`.
- Extracción estructurada de datos: con thinking desactivado (`enable_thinking: false`) el modelo extrae IDs, etiquetas y campos JSON cortos sin consumir el presupuesto de salida en razonamiento, lo que lo hace adecuado para pipelines de parsing documental.
- Asistencia al cliente en dispositivo: al ser un modelo de 4B desplegable localmente, permite gestionar conversaciones multi-turno sin enviar datos a la nube, con contexto suficiente para historiales moderados.
- Automatización de tareas de software en CI/CD: su soporte de tool calling y planificación multi-paso permite encadenarlo a scripts de build, linters o gestores de incidencias mediante function calling.
- Razonamiento matemático y resolución de problemas: el nivel `high` está pensado para tareas que requieren cadena de razonamiento, aceptando mayor latencia a cambio de precisión.
- Despliegue en dispositivos con recursos limitados: su tamaño de 4B y la disponibilidad de GGUF lo hacen viable en portátiles y estaciones de trabajo sin GPU de datacenter, con eficiencia declarada comparable o mejor que Qwen3.5-4B y Gemma-E4B.
- Procesamiento bilingüe inglés-chino: útil para aplicaciones de soporte o documentación que operen en ambos idiomas.

## Benchmarks y rendimiento

El autor publica gráficas de benchmarks (agent, code, math, general y knowledge) comparando con modelos on-device de tamaño similar y con modelos de ~9B, pero los valores numéricos no están incluidos en la información textual disponible. Los únicos datos cuantitativos publicados son los del análisis de esfuerzo de razonamiento:

| Métrica (high → low) | Spark-X2.6-4B | Spark-X2.6-1.7B |
|---|---|---|
| Caída de puntuación media | 1,7 puntos | 4,0 puntos |
| Reducción de longitud de salida | 22,0 % | 37,3 % |

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.112 millones de parámetros, en FP16 rondaría los 8,2 GB de pesos y en cuantizaciones de 4 bits aproximadamente 2,3 GB, aunque estas cifras son estimaciones a partir del tamaño y no datos publicados.
- GPU recomendadas: no especificadas por el autor; el modelo está orientado a inferencia en dispositivo y edge.
- GPU de consumo: viable en GPUs consumer con suficiente memoria para la cuantización elegida; el repositorio GGUF y la guía de LM Studio indican soporte para ejecución local.
- Opciones de despliegue: transformers (con `custom_code`), llama.cpp (`llama-server` con `--jinja` y `--reasoning-effort`), LM Studio y cualquier runtime compatible con la API OpenAI.
- Latencia y throughput: no disponibles; el autor afirma eficiencia de inferencia igual o mejor que Qwen3.5-4B y Gemma-E4B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B | 4,11B | no disponible | Apache 2.0 | HF (safetensors y GGUF) | Presupuesto de razonamiento configurable; comparado por el autor con modelos de ~9B |
| Spark-X2.5-4B | 4B (aprox.) | no disponible | no disponible | HF | Predecesor con la misma arquitectura; X2.6 mejora solo vía post-entrenamiento |
| Qwen3.5-4B | 4B (aprox.) | no disponible | no disponible | no disponible | Referencia de eficiencia de inferencia citada por el autor |
| Gemma-E4B | no disponible | no disponible | no disponible | no disponible | Referencia de eficiencia de inferencia citada por el autor |

## Limitaciones y advertencias

- El razonamiento y la respuesta final comparten el presupuesto de salida; incluso con `reasoning_effort: low` la generación puede agotarse con contenido final vacío en tareas de extracción. Hay que validar que la respuesta esté presente antes de usar el valor extraído.
- Solo soporta inglés y chino de forma declarada; el rendimiento en castellano no está garantizado.
- No se publican cifras de contexto máximo ni detalles del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo y alucinación.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de conocimiento general y razonamiento complejo con presupuesto bajo.
- Para acciones de agente se recomienda verificar el nombre de herramienta y los argumentos devueltos; el autor sugiere reintentar con `high` si el resultado es incorrecto o incompleto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias de `custom_code` y los términos de los repositorios asociados.
- El modelo requiere `trust_remote_code` o código personalizado en transformers, lo que añade superficie de riesgo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- FAQ de extracción y ajustes de LM Studio: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/FAQ.md
- Wiki y FAQ del proyecto: https://github.com/XHToken/Spark-X2.6/wiki/FAQ
- Runtimes locales: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#local-runtimes
- Extracción estructurada con Spark-X2.6-4B: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#structured-extraction-with-spark-x26-4b
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
