# Privoid-ai/Qwen-35B-For-12GB-VRAM

## Resumen

Qwen-35B-For-12GB-VRAM es una versión cuantizada y podada del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Privoid-ai en formato GGUF para llama.cpp. El objetivo declarado es ejecutar un modelo de 35B parámetros totales (con 3B activos por token) en GPUs de 12 GB de VRAM, como la RTX 3060 12GB o la RTX 4070, manteniendo un contexto de 32K tokens. Para lograrlo, el autor aplica poda de expertos mediante la técnica REAP (192 de 256 expertos retenidos) y cuantización IQ2_S guiada por imatrix, orientada específicamente a código, flujos de trabajo agénticos y function calling.

El modelo base es un transformer MoE de la familia Qwen4 con arquitectura `qwen4exp`, que incorpora una tabla de embeddings por capa (`per_layer_token_embd.weight`) de aproximadamente 11,5 GB que se recomienda mantener en RAM del sistema, lo que reduce la huella en VRAM a unos 8,23 GB de pesos y 9,2 GiB de pico con 32K de contexto. La licencia es Apache 2.0 y el repositorio ocupa 39,9 GB, con 1.168 descargas en el momento de la consulta.

La relevancia de esta ficha radica en que demuestra una estrategia concreta de compresión agresiva (poda de expertos + cuantización de baja precisión) para llevar modelos MoE grandes a hardware de consumo, con métricas de rendimiento publicadas por el autor en tareas de generación de código one-shot sobre una RTX 3060.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), con tabla de embeddings por capa (`per_layer_token_embd.weight`) |
| Parametros totales | 47.459.759.232 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (según la denominación A3B del modelo base) |
| Longitud de contexto | 32K tokens (soportado en 9,2 GiB de VRAM según el autor) |
| Tipos de cuantizacion | GGUF IQ2_S (archivo principal `Qwen4-35B-A3B-REAP25-IQ2_S.gguf`); la tabla de embeddings en IQ4_NL |
| Idiomas soportados | Inglés (`en` en la model card); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una adaptación del MoE Qwen/Qwen4-35B-A3B, con 256 expertos en el modelo original de los cuales se retienen 192 tras aplicar poda REAP (expert pruning). La cuantización se realiza con IQ2_S guiada por imatrix, un método que ajusta los parámetros de cuantización según la importancia de las activaciones, orientado a preservar el rendimiento en código y tool calling. La tabla de embeddings por capa (`per_layer_token_embd.weight`), de unos 11,5 GB y ~20,5B parámetros en IQ4_NL, se recomienda descargar a RAM del sistema mediante `-ot "per_layer_token_embd\.weight=CPU"`, ya que funciona como búsqueda O(1) de tokens y no requiere multiplicación matricial intensiva.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El autor referencia el paper arXiv:2510.13999 en los tags, pero no se incluyen detalles del mismo en la información proporcionada. La innovación principal de esta ficha es la combinación de poda de expertos y cuantización de baja precisión para reducir la huella de VRAM de 24-36 GB a 9,2 GiB manteniendo, según el autor, el 81% de la puntuación de código y tool calling del modelo completo en Q8_0.

## Capacidades

- Generación de texto y código en inglés, con énfasis en código front-end (HTML, JavaScript) y aplicaciones web one-shot.
- Razonamiento y generación de código en un solo paso (one-shot), con ejemplos de aplicaciones completas generadas sin ediciones humanas.
- Soporte de tool calling y function calling nativo (mencionado BFCL en la model card).
- Flujos de trabajo agénticos de codificación: integración declarada con Claude Code, Cline, Roo Code, OpenCode y Aider.
- Capacidad multilingüe: no disponible (solo se declara inglés).
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de aplicaciones web one-shot en local: el modelo puede producir archivos HTML completos con CSS y JavaScript a partir de un único prompt, como demuestran los ejemplos del autor (web de agencia, simulador de galaxia, enjambre de boids, juego Snake). Es adecuado porque el contexto de 32K permite incluir especificaciones detalladas y el modelo cabe en una GPU de 12 GB.
- Asistente de codificación agéntico en el IDE: integrado en herramientas como Cline, Roo Code o Aider, el modelo puede ejecutar ciclos multi-paso de lectura de archivos, edición y verificación de código gracias a su soporte de tool calling y su ventana de 32K tokens.
- Automatización de tareas de desarrollo en pipelines locales: con function calling nativo, puede invocar herramientas de compilación, ejecución de tests o gestión de archivos en entornos de CI/CD autoalojados donde no se quiere depender de APIs externas.
- Prototipado rápido de interfaces y visualizaciones: la capacidad de generar código front-end en un solo paso permite crear prototipos funcionales de dashboards, simulaciones o juegos en minutos sobre hardware de consumo.
- Evaluación de modelos MoE comprimidos en investigación: el repositorio sirve como caso de estudio reproducible de poda REAP + cuantización IQ2_S para investigadores que estudian el equilibrio entre compresión y rendimiento en modelos MoE.
- Despliegue de asistente de código en estaciones de trabajo con GPU de 12 GB: para equipos con RTX 3060, 4070 o 3080 12GB que necesitan un modelo de código local sin acceso a la nube, con 9,2 GiB de pico de VRAM y ~16 GB de RAM del sistema.
- Educación y experimentación con llama.cpp: el formato GGUF y las instrucciones de descarga parcial a CPU permiten estudiar el comportamiento de modelos MoE grandes en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, BFCL) en la información disponible. El autor solo reporta métricas de sus demostraciones de generación de código one-shot en una RTX 3060 12GB:

| Demostración | Líneas | Tiempo | Velocidad | VRAM usada |
|---|---|---|---|---|
| Web de agencia AI & Product Design | 402 | 112,6 s (5.832 tokens) | no disponible | 8,64 GiB |
| Simulador de agujero negro y galaxia | 156 | 39,4 s | 70,1 tok/s | 9,74 GiB |
| Enjambre de boids bioluminiscente | 243 | 46,9 s | 69,1 tok/s | 9,63 GiB |
| Snake cyberpunk con autopiloto | 248 | 46,1 s (107,6 s con carga concurrente) | 70 tok/s | 9,62 GiB |

El autor afirma que el modelo retiene el 81% de la puntuación de código y tool calling del modelo completo en Q8_0 y que es 4,6 veces mejor que una cuantización ingenua sin poda para 12 GB, pero no se proporcionan las puntuaciones absolutas ni la metodología de evaluación.

## Requisitos de hardware

- VRAM estimada: 9,2 GiB de pico con contexto de 32K tokens según el autor; pesos en GPU de 8,23 GB.
- RAM del sistema: ~16 GB recomendados, ya que la tabla de embeddings por capa (~11,5 GB) se descarga a CPU con `-ot "per_layer_token_embd\.weight=CPU"`.
- GPUs objetivo: RTX 3060 12GB, RTX 4070 / 4070 Super, RTX 3080 12GB, RTX 5070, RX 6700 XT, RX 7700 XT.
- Cabe en GPU de consumo: sí, en modelos con 12 GB de VRAM o más.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: ~70 tok/s en RTX 3060 12GB durante generación de código; 39-113 s para archivos HTML de 156-402 líneas.
- Tamaño del repositorio: 39,9 GB (incluye múltiples archivos y demostraciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Privoid-ai/Qwen-35B-For-12GB-VRAM | 47,46B totales (3B activos) | 32K | Apache 2.0 | GGUF en Hugging Face | Poda REAP + IQ2_S, optimizado para 12 GB VRAM |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache 2.0 (según modelo derivado) | Hugging Face | Requiere 24-36 GB+ VRAM según el autor |
| Cuantización GGUF ingenua de Qwen4-35B-A3B para 12 GB | 35B-A3B | no disponible | Apache 2.0 | GGUF | El autor indica que rinde 4,6 veces peor en código/tool calling que esta versión podada |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE de ~30-40B en GGUF) en la información proporcionada.

## Limitaciones y advertencias

- La poda REAP retiene 192 de 256 expertos, lo que puede degradar capacidades fuera del dominio de código y tool calling; no se han publicado evaluaciones generales (MMLU, razonamiento, matemáticas).
- La cuantización IQ2_S es de muy baja precisión; se espera pérdida de calidad respecto al modelo base en tareas no evaluadas por el autor.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación en código: los ejemplos one-shot son demostraciones cualitativas sin verificación funcional exhaustiva publicada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de derivación deben verificarse; el autor lo etiqueta como "community compression release".
- El requisito de descargar la tabla de embeddings a RAM (~11,5 GB) implica que el sistema necesita ~16 GB de RAM además de la VRAM; en equipos con menos RAM el rendimiento puede degradarse.
- No se han publicado resultados de benchmarks estandarizados ni comparativas formales con otros modelos.
- El repositorio ocupa 39,9 GB, lo que puede ser un obstáculo para descargas en entornos con ancho de banda limitado.
- La fecha de creación del repositorio (2026-12-11) y la referencia al paper arXiv:2510.13999 no han podido verificarse en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Privoid-ai/Qwen-35B-For-12GB-VRAM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio alternativo mencionado en la model card: https://huggingface.co/Privoid-ai/Qwen4-35B-A3B-12GB-VRAM-GGUF
- Paper referenciado en tags: arXiv:2510.13999 (no verificado en la información disponible)
- Perfil del autor: https://huggingface.co/Privoid-ai
