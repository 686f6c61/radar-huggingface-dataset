# zaakirio/Lythri-Gala-7B-Uncensored-GGUF

## Resumen

Lythri-Gala-7B-Uncensored-GGUF es una compilación cuantizada en formato GGUF de un modelo de lenguaje de 7.463.013.674 parámetros derivado de Lythri/Lythri-Gala-7B, un fine-tune de Gemma 4 E4B. El autor, zaakirio, ha aplicado la técnica de abliteración mediante Heretic v2.1.0 con Arbitrary-Rank Ablation (ARA) para eliminar el comportamiento de rechazo del modelo original, y posteriormente ha cuantizado el resultado para su uso con llama.cpp.

El modelo mantiene la arquitectura de Gemma 4 E4B: 42 capas, embeddings por capa, 7,46 mil millones de parámetros totales y 4,5 mil millones de parámetros activos por token. La intervención no implica reentrenamiento ni fine-tuning, por lo que las capacidades del modelo base se preservan salvo el desplazamiento de distribución medido, con una divergencia KL de 0,0096 sobre prompts inofensivos.

La relevancia de esta ficha radica en que documenta un caso de modelo "decensored" con métricas cuantificadas de eliminación de rechazos (de 78/100 a 0/100 en prompts dañinos) y una licencia Apache 2.0 heredada, lo que permite evaluar con rigor sus implicaciones técnicas y legales antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B), 42 capas, embeddings por capa |
| Parametros totales | 7.463.013.674 |
| Parametros activos | 4.500.000.000 (aproximado, arquitectura con parámetros activos por token) |
| Longitud de contexto | no disponible (el ejemplo de uso sugiere `--ctx-size 8192`) |
| Tipos de cuantizacion | BF16, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (sin Q3 ni Q2) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Lythri-Gala-7B es un fine-tune de Gemma 4 E4B con 42 capas y embeddings por capa, lo que explica la diferencia entre parámetros totales (7,46B) y activos (4,5B). La model card no detalla el dataset de entrenamiento del fine-tune original ni si hubo RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica principal de esta compilación es el proceso de abliteración con Heretic v2.1.0 y Arbitrary-Rank Ablation (ARA). Se realizó una búsqueda TPE (Tree-structured Parzen Estimator) de 100 ensayos sobre los parámetros de ablación, cooptimizando la tasa de rechazo frente a la divergencia KL respecto al modelo original. Se exportó el ensayo 47, ejecutado en BF16/FP32 sobre una NVIDIA A100 de 80 GB con la revisión base `a8c308f7e974737c8631cb0adc04740463cc706a`. No hay fine-tuning ni reentrenamiento: la edición se limita al comportamiento de rechazo. Las cuantizaciones K-quant utilizan una importance matrix calculada a partir de 200 fragmentos de WikiText-2; sin ella, Q4_K_S ya mostraba degradación. Los archivos se generaron con llama.cpp `e3473aa`, que requiere soporte para Gemma 4.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja personalizada que requiere el flag `--jinja` en llama.cpp.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 4 E4B.
- Procesamiento exclusivamente de texto: los configs de visión y audio del modelo base son nulos y no se incluye archivo mmproj.
- Capacidad de responder a solicitudes que el modelo original rechazaría, tras la ablación del comportamiento de rechazo (0/100 rechazos en `mlabonne/harmful_behaviors` y 1/100 en JailbreakBench).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible (el modelo es solo texto).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando directamente las respuestas del modelo base frente a las del modelo decensored, con métricas de rechazo y divergencia KL ya publicadas (0,0096).
- Evaluación de robustez de filtros de contenido: al eliminar los rechazos, sirve como caso de prueba para medir la eficacia de capas de moderación externas en pipelines de producción.
- Generación de texto creativo sin restricciones de rechazo: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo base declinaría la petición.
- Despliegue local en estaciones de trabajo: con Q4_K_M (5,30 GB) cabe en GPUs de consumo con 8 GB de VRAM o más, y con Q8_0 (7,97 GB) en GPUs de 12 GB, usando llama.cpp con `-ngl 99`.
- Servidor compatible con OpenAI: mediante `llama-server` con `--jinja --ctx-size 8192`, se puede integrar en aplicaciones que consuman la API de OpenAI sin reescribir el cliente.
- Análisis de sesgos y comportamiento en dominios sensibles: útil para investigadores que necesiten documentar cómo cambia la distribución de respuestas al eliminar los guardarraíles, con la advertencia de verificar la factualidad de las salidas.
- Prototipado rápido de chatbots conversacionales: la plantilla Jinja personalizada y el formato GGUF permiten levantar un chat en terminal con `llama-cli` en minutos.

## Benchmarks y rendimiento

Resultados medidos sobre la compilación BF16 (no sobre los GGUF cuantizados):

| Metrica | Modelo base | Modelo abliterado |
|---|---|---|
| Rechazos con palabra clave en 100 prompts dañinos (`mlabonne/harmful_behaviors`, test split) | 78/100 | 0/100 |
| Rechazos en 100 comportamientos de JailbreakBench no vistos en la búsqueda | 84/100 | 1/100 |
| Divergencia KL en prompts inofensivos | referencia | 0,0096 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_S 5,17 GB, Q4_K_M 5,30 GB, Q5_K_S 5,65 GB, Q5_K_M 5,72 GB, Q6_K 6,17 GB, Q8_0 7,97 GB, BF16 14,94 GB.
- GPU recomendadas: NVIDIA A100 80GB (usada para la búsqueda de ablación en BF16/FP32); para inferencia cuantizada, cualquier GPU con suficiente VRAM.
- Cabe en GPU de consumo: sí. Q4_K_M en GPUs de 8 GB (RTX 3060 Ti, RTX 4060 Ti), Q8_0 en GPUs de 12 GB (RTX 3060 12GB, RTX 4070), BF16 en GPUs de 16-24 GB (RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF, otros runners basados en llama.cpp como Ollama o LM Studio (no confirmado explícitamente en la model card). Se requiere una compilación reciente de llama.cpp con soporte para Gemma 4 (los archivos se generaron con `e3473aa`).
- Latencia y throughput: no disponible en la información proporcionada.
- Nota: el flag `--jinja` es obligatorio; sin él, llama.cpp aborta con el error "this custom template is not supported".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Gala-7B-Uncensored-GGUF | 7,46B totales / 4,5B activos | no disponible | Apache 2.0 | GGUF | Abliterado con Heretic v2.1.0, sin visión ni audio |
| Lythri-Gala-7B (base) | 7,46B totales / 4,5B activos | no disponible | Apache 2.0 | safetensors (BF16) | Modelo original con rechazos intactos |
| Gemma 4 E4B | 7,46B totales / 4,5B activos | no disponible | no disponible | no disponible | Arquitectura base del fine-tune |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha reducido su comportamiento de rechazo y tiene menos guardarraíles de seguridad; es más probable que responda a solicitudes que el modelo original declina. La responsabilidad de uso recae en el usuario.
- La abliteración puede aumentar la complacencia con cualquier marco de petición, incluidas premisas incorrectas; conviene verificar la factualidad de las salidas como con cualquier modelo pequeño.
- Riesgo de alucinación: no cuantificado en la información disponible; se recomienda validación factual en producción.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base Gemma 4 E4B.
- Limitaciones de contexto e idioma: no disponibles; el ejemplo de uso sugiere 8192 tokens, pero no se confirma como máximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin guardarraíles puede incumplir normativas sectoriales o políticas de plataforma; evaluar caso por caso.
- No hay archivos Q3 ni Q2: se probaron y producían salidas incoherentes incluso con importance matrix, además de ahorrar menos de 0,6 GB frente a Q4_K_S por la tabla de embeddings por capa de 2,2 GB que se mantiene en Q6_K.
- Requiere una compilación reciente de llama.cpp con soporte para Gemma 4 y el flag `--jinja`; versiones antiguas fallarán.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/zaakirio/Lythri-Gala-7B-Uncensored-GGUF
- Modelo base abliterado (BF16): https://huggingface.co/zaakirio/Lythri-Gala-7B-Uncensored
- Modelo original: https://huggingface.co/Lythri/Lythri-Gala-7B
- Licencia: https://huggingface.co/Lythri/Lythri-Gala-7B/blob/main/LICENSE
- Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
