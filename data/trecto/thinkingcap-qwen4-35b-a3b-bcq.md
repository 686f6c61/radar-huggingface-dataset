# Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ

## Resumen

ThinkingCap-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B desarrollado por BottleCap AI. El modelo base es un transformer de arquitectura MoE (mezcla de expertos) con 35B parámetros totales y 3B activos, y ThinkingCap lo modifica para reducir en un 29 % la longitud de los tokens de razonamiento manteniendo una precisión cercana al modelo original. Esta versión BCQ, publicada por Trecto, cambia únicamente el formato de pesos para que el modelo pueda ejecutarse en la GPU integrada AMD BC-250.

La relevancia de esta ficha radica en que BCQ no es un formato genérico como GGUF: es un formato de pesos nativo para GPU diseñado específicamente para la AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada), y solo funciona con el runtime PreonStar (p36), commit 4882b3d o superior. El pack ocupa 24,9 GB en el repositorio, con 11,81 GiB de pesos residentes en GPU, una tabla PLE n-gram de 10,13 GiB mapeada en host y una cabeza MTP opcional de 259,7 MiB.

El modelo soporta ocho idiomas (inglés, chino, portugués, español, japonés, coreano, ruso y árabe) y se distribuye bajo licencia Apache 2.0. Está pensado para desarrolladores que trabajan con hardware AMD BC-250 y necesitan ejecutar un MoE de 35B con contexto largo (hasta 65.536 tokens según el ejemplo de uso) en un entorno de memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hyper-connections y MTP head |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 65.536 tokens (ejemplo de uso con `-c 65536`) |
| Tipos de cuantizacion | BCQ v3.0: expertos enrutados 2,670 bpw, trunk 7,05 bpw (q8r/q6r), cabeza bucketed (q8r + nf4b), tabla PLE n-gram q4 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (safetensors empaquetados + `ple_ngram.bin` + `bcq.json`), no compatible con GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados por capa, complementado con proyecciones GatedDeltaNet, hyper-connections y una cabeza MTP (multi-token prediction) para decodificación especulativa. ThinkingCap modifica las proyecciones de atención q/k/v/o, las proyecciones de entrada/salida de GatedDeltaNet y el experto compartido con cambios relativos de hasta el 0,25 %, mientras que los 256 expertos enrutados, routers, normas, hyper-connections, `lm_head`, `embed_tokens` y las tablas PLE n-gram permanecen idénticos al Qwen4-35B-A3B original. La cabeza MTP tampoco se reentrena, lo que explica que la decodificación especulativa rinda menos en este modelo que en el base.

La cuantización BCQ se construyó con la herramienta bcq-quant, regenerando todas las referencias de calibración y del profesor a partir de los pesos BF16 de ThinkingCap. El pack resultante incluye 11,81 GiB de pesos residentes en GPU (expertos enrutados a 2,670 bpw, trunk a 7,05 bpw, cabeza bucketed de 322 MiB), 10,13 GiB de tabla PLE n-gram en q4 mapeada en host y una cabeza MTP opcional de 259,7 MiB. La cabeza de salida usa un esquema bucketed: 72.791 filas calientes en q8r y 175.529 filas frías en nf4b, seleccionadas a partir de la masa de evaluación en eval6 y en un conjunto de calibración de Wikipedia en 20 idiomas.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking), con una reducción del 29 % en tokens de salida de razonamiento respecto al base.
- Generación de código y tareas agénticas de código, con buen rendimiento medido en el dominio agentic_code (PPL BCQ 2,447 frente a 2,430 en BF16).
- Razonamiento matemático, con PPL BCQ 1,858 frente a 1,862 en BF16 en el dominio math.
- Uso de herramientas (tool calling), con el mejor rendimiento relativo en el dominio tools (KL 0,0323, top-1 97,09 %).
- Conversación multi-turno en contexto largo, gracias a la ventana de hasta 65.536 tokens.
- Capacidades multilingües en ocho idiomas, con KL específico medido por idioma (pt 0,0015, es 0,0010, zh 0,0034, ja 0,0017, ru 0,0017, ar 0,0018, ko 0,0038).
- Decodificación especulativa mediante cabeza MTP opcional, con una mejora de aproximadamente el 16 % sobre decodificación plana en el hardware BC-250.

## Casos de uso

- Asistencia en programación sobre hardware AMD BC-250: el modelo puede ejecutarse en la GPU integrada con 11,81 GiB de pesos residentes y generar código en un entorno de escritorio o estación de trabajo con memoria unificada, aprovechando el dominio agentic_code con top-1 del 92,23 %.
- Automatización de tool calling en pipelines internos: el dominio tools muestra el KL más bajo (0,0323) y top-1 del 97,09 %, lo que lo hace adecuado para orquestar llamadas a APIs y funciones en flujos de trabajo con contexto de hasta 65.536 tokens.
- Razonamiento matemático en entornos educativos o de análisis: el dominio math mantiene una perplejidad prácticamente idéntica al BF16 (1,858 frente a 1,862), por lo que sirve para resolver problemas paso a paso con modo de pensamiento sin degradación apreciable.
- Chat multilingüe en atención al cliente: soporta ocho idiomas con KL bajo en pt, es, ja, ru y ar (entre 0,0010 y 0,0018), lo que permite conversaciones multi-turno con contexto largo en mercados hispanohablantes, lusófonos y asiáticos.
- Despliegue de agentes multi-paso en estaciones BC-250: el modelo puede mantener razonamiento encadenado con decodificación especulativa MTP activada (unos 111 t/s frente a 96 t/s sin MTP), útil para tareas agénticas que requieren varias iteraciones.
- Investigación y evaluación de cuantizaciones: al ser un pack BCQ con métricas KL y top-1 publicadas por dominio e idioma, sirve como referencia para estudiar el impacto de la cuantización en modelos MoE sobre hardware AMD.
- Prototipado de asistentes con thinking mode: la reducción del 29 % en tokens de razonamiento permite respuestas más rápidas en tiempo de respuesta percibido, aunque la latencia exacta no se ha medido en la información disponible.

## Benchmarks y rendimiento

Evaluación eval6 sobre tokens de turno de asistente, profesor BF16 de ThinkingCap, top-4096, runtime p36 con K q8_0 y V q4_0:

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,440 | 1,460 | 0,0323 | 97,09 % | 99,93 % |
| agentic_code | 10.013 | 2,430 | 2,447 | 0,0598 | 92,23 % | 99,53 % |
| math | 14.916 | 1,862 | 1,858 | 0,0734 | 94,63 % | 99,83 % |
| chat | 17.080 | 3,083 | 3,103 | 0,0833 | 89,85 % | 99,72 % |
| Todos los tokens de asistente | 47.398 | 2,294 | 2,305 | 0,0694 | 92,68 % | 99,74 % |

Evaluador Torch (`bcq_eval6.py`, sin cuantización KV en runtime):

| Modelo | KL todos los tokens de asistente | Top-1 |
|---|---:|---:|
| ThinkingCap BCQ | 0,0663 | 92,93 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta) | 0,0671 | 92,79 % |

Rendimiento en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar 2dd0e50, 2026-12-11):

| Decodificación | Qwen4-35B-A3B-BCQ v3.0 | ThinkingCap BCQ |
|---|---:|---:|
| MTP off | 95,7–96,0 t/s | 95,9–96,5 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 150,1–154,0 t/s | 110,9–111,7 t/s |

## Requisitos de hardware

- GPU: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada) es el único hardware soportado por el formato BCQ.
- VRAM estimada: 11,81 GiB de pesos residentes en GPU, más 10,13 GiB de tabla PLE n-gram mapeada en host y 259,7 MiB opcionales de cabeza MTP.
- No cabe en GPUs consumer convencionales (RTX 4090, etc.) porque el formato BCQ solo lo ejecuta el runtime PreonStar sobre BC-250.
- Opciones de despliegue: exclusivamente PreonStar (p36), commit 4882b3d o superior (tag bcq-v3.0); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 95,9–96,5 t/s sin MTP y 110,9–111,7 t/s con MTP en contexto de 2K y 128 tokens generados.
- Latencia: no disponible; el tiempo hasta la respuesta no se midió, aunque el modelo emite aproximadamente un 29 % menos tokens de salida que el base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Hardware |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-BCQ | 35B totales / 3B activos | 65.536 tokens | Apache 2.0 | BCQ | AMD BC-250 (PreonStar) |
| Qwen4-35B-A3B-BCQ v3.0 | 35B totales / 3B activos | 65.536 tokens | Apache 2.0 | BCQ | AMD BC-250 (PreonStar) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 | GPU convencional |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 | GPU convencional |

## Limitaciones y advertencias

- El formato BCQ no es GGUF y solo se ejecuta en PreonStar (p36) commit 4882b3d o superior; binarios anteriores rechazan la cabeza bucketed al cargar.
- La cabeza MTP no se reentrenó, por lo que la decodificación especulativa rinde menos que en el modelo base (110,9–111,7 t/s frente a 150,1–154,0 t/s) y solo aporta un 16 % sobre decodificación plana.
- El modelo está atado al hardware AMD BC-250; no es desplegable en GPUs NVIDIA ni en GPUs consumer convencionales.
- La cuantización introduce una pérdida medible: KL de 0,0694 en runtime y top-1 del 92,68 % en tokens de asistente, con el dominio chat como el más afectado (top-1 89,85 %).
- El rendimiento en el dominio chat es el más bajo de los cuatro evaluados, lo que puede afectar a conversaciones abiertas.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas publicadas son de perplejidad y KL, no de exactitud en tareas.
- Riesgo de alucinación inherente al modelo base y a la cuantización; no se documentan sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue requiere el runtime PreonStar, cuya licencia y condiciones no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del pack.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/ThinkingCap-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Pack BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantización bcq-quant: https://github.com/Trecto34/bcq-quant
