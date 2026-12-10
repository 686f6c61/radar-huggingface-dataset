# qualcomm-ai-hub-community/Qwen3.5-2B-NPU-fraQtl

## Resumen

Qwen3.5-2B-NPU-fraQtl es una cuantización Q4_0 en formato GGUF del modelo Qwen/Qwen3.5-2B, publicada por el contribuidor fraQtl a través del repositorio comunitario qualcomm-ai-hub-community. Su particularidad es que está optimizada para ejecutarse en la NPU Hexagon de los SoC Snapdragon de Qualcomm mediante el backend Hexagon de llama.cpp, lo que la orienta a inferencia on-device en dispositivos edge (móviles, portátiles ARM, plataformas embebidas). El modelo base, de aproximadamente 1.880 millones de parámetros, es un transformer denso de la familia Qwen3.5 orientado a generación de texto, conversación y uso de herramientas.

La relevancia de esta ficha no reside en el modelo base, sino en el proceso de cuantización: el autor aplica redondeo ponderado por Hessiano (GPTQ) en lugar del redondeo al vecino más cercano, con una matriz de importancia extraída de conversaciones de chat y tool-use renderizadas con la plantilla de chat de Qwen. Además, fija cada tensor al mapa de tipos Q4_0 de unsloth (todos compatibles con Hexagon) e introduce una corrección de escalas plegada en los parámetros almacenados sin aumentar el tamaño del fichero.

El resultado es un fichero de 1.214.873.792 bytes que, según las mediciones del autor, se mantiene más cerca del modelo original en bf16 que la alternativa Q4_0 de unsloth, tanto en divergencia KL como en número de respuestas alteradas sobre MMLU-Pro, y ligeramente por delante en tool calling (BFCL v4 live). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-2B); pesos cuantizados en GGUF Q4_0 |
| Parametros totales | 1.881.825.088 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado); todos los tensores fijados al mapa de tipos Q4_0 de unsloth, compatibles con Hexagon |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen3.5-2B-fraQtl-NPU-Q4_0.gguf, 1.214.873.792 bytes, sha256 74e137217d9960a5f14b33ffe8290a852380d1ed49548f860c1fa8bd9807ccaa) |
| Modelo base | Qwen/Qwen3.5-2B (relacion: quantized) |
| Tarea | text-generation |
| Repositorio | qualcomm-ai-hub-community (contribuidor: fraQtl) |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer denso de unos 1.880 millones de parámetros desarrollado por el equipo Qwen. Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base; esos datos deben consultarse en la model card original de Qwen/Qwen3.5-2B. Lo que sí documenta el autor es el proceso de cuantización, que constituye la aportación técnica de este repositorio.

La conversión consta de tres pasos. Primero, redondeo ponderado por Hessiano según el método GPTQ (Frantar et al., 2022) en lugar de round-to-nearest, usando una matriz de importancia construida a partir de una mezcla de calibración de conversaciones de chat y de tool-use renderizadas con la plantilla de chat propia de Qwen. Segundo, fijación de todos los tensores al mapa de tipos Q4_0 de unsloth, garantizando que cada tipo sea soportado por el backend Hexagon. Tercero, una corrección de escalas orientada al modelo original, plegada en las escalas almacenadas sin cambiar bytes ni tipos. El fichero resultante ocupa 64 bytes menos que el Q4_0 de unsloth y mantiene el mismo esquema de cuantización.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a instrucciones; el autor evalúa con el modo de pensamiento desactivado (thinking off) y respuesta por primera letra en MMLU-Pro.
- Tool calling / function calling: evaluado con BFCL v4 live (2.251 prompts), incluyendo la capacidad de decidir cuándo no invocar una herramienta (605 aciertos de 884 en el conjunto de no-llamada).
- Ejecución en NPU Hexagon de Snapdragon mediante el backend Hexagon de llama.cpp; también funciona en CPU y GPU con el mismo fichero GGUF.
- Inferencia on-device y en entornos edge, gracias al tamaño reducido del fichero (aproximadamente 1,2 GB).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio o modo de pensamiento explícito: no disponibles en la información proporcionada (el autor evalúa con thinking off, pero no detalla la implementación del modo).

## Casos de uso

- Asistentes conversacionales on-device: el fichero Q4_0 de 1,2 GB cabe en la memoria de un dispositivo Snapdragon y puede ejecutarse en la NPU Hexagon, permitiendo un asistente local sin conexión y con baja latencia percibida.
- Automatización de tareas con herramientas en movilidad: el modelo demuestra capacidad de tool calling en BFCL v4 live (927 llamadas correctas de 1.351 y 605 rechazos correctos de 884), lo que lo hace apto para agentes ligeros que invocan APIs locales del dispositivo (calendario, contactos, ajustes).
- Procesamiento de texto en el borde de la red: clasificación, resumen y extracción de entidades en flujos de datos que no pueden salir del dispositivo por requisitos de privacidad, aprovechando el contexto conversacional del modelo base.
- Prototipado rápido en portátiles ARM con Snapdragon X: usar llama.cpp con el backend Hexagon para validar pipelines de generación de texto antes de mover cargas a servidores.
- Evaluación de cuantizaciones para despliegue: el repositorio incluye métricas reproducibles (KL, MMLU-Pro, BFCL v4) que sirven como referencia para comparar estrategias de cuantización en proyectos de ingeniería de modelos.
- Integración en aplicaciones de escritorio y CLI: mediante `llama-cli -hf fraQtl/Qwen3.5-2B-NPU-GGUF:Q4_0`, se puede incorporar generación de texto local en herramientas de línea de comandos o editores sin depender de servicios en la nube.
- Chat de soporte técnico de baja complejidad: para consultas acotadas donde el coste de inferencia en la nube no está justificado, el modelo puede resolver respuestas guiadas con la plantilla de chat de Qwen.

## Benchmarks y rendimiento

Datos publicados por el autor. MMLU-Pro con las 12.032 preguntas, thinking off, respuesta por primera letra, todos los ficheros verificados por sha256 y puntuados en la misma ejecución.

| Fichero | Bytes | Respuestas cambiadas vs original | Respuestas correctas rotas | Correctas |
|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.5-2B) | no disponible | — | — | 3.633 |
| unsloth Q4_0 | 1.214.873.856 | 4.315 | 871 | 3.391 |
| fraQtl NPU Q4_0 (este repo) | 1.214.873.792 | 3.663 | 752 | 3.401 |

Tool calling con BFCL v4 live (bfcl-eval, 2.251 prompts live, greedy, thinking off):

| Fichero | Total | Llamadas correctas /1.351 | Rechazos correctos /884 | Rotas vs original |
|---|---|---|---|---|
| Original bf16 | 1.577 | 955 | 608 | — |
| unsloth Q4_0 | 1.532 | 917 | 601 | 139 |
| fraQtl NPU Q4_0 (este repo) | 1.546 | 927 | 605 | 115 |

Divergencia KL respecto al original bf16 en 144 ventanas de texto congeladas (tarea = instrucciones + tool calling; general = conocimiento + razonamiento), bootstrap emparejado con intervalos del 95 %:

| Fichero | Comparado con | Cambio KL tarea | KL tarea (este vs comparado) | Cambio KL general | KL general (este vs comparado) | Ventanas con menor KL (tarea / general) |
|---|---|---|---|---|---|---|
| NPU Q4_0 74e13721 | unsloth Q4_0 cd70221b | −40,8 % [−42,2; −39,3] | 0,02523 vs 0,04266 | −27,2 % [−30,2; −24,3] | 0,02601 vs 0,03575 | 80/80 · 63/64 |

Diferencias emparejadas frente a unsloth Q4_0: respuestas cambiadas 1.322 solo nuestras frente a 1.974 solo suyas (McNemar exacto p = 5,5 × 10⁻³⁰); respuestas correctas rotas 266 frente a 385 (p = 3,5 × 10⁻⁶); correctas 697 frente a 687 (sin diferencia). En BFCL v4, diferencias totales +14 [−11,3], llamadas +10 [−9,2], rechazos +4 [−12,4]: no significativas, con el límite inferior de rechazos a 0,4 filas del umbral de −12,0 fijado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos en Q4_0, más overhead de contexto y de runtime de llama.cpp (no cuantificado en la información disponible).
- GPU recomendadas: no hay una recomendación explícita del autor; el fichero funciona en CPU y GPU con llama.cpp. Para NPU, requiere un SoC Snapdragon con Hexagon y el backend Hexagon de llama.cpp.
- Cabe en GPU de consumo: sí, por tamaño (1,2 GB) es compatible con GPUs de consumo con suficiente memoria libre; el autor no especifica modelos concretos.
- Opciones de despliegue: llama.cpp (backend Hexagon para NPU; CPU y GPU estándar), con invocación directa mediante `llama-cli -hf fraQtl/Qwen3.5-2B-NPU-GGUF:Q4_0`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no medidos en dispositivo para este tamaño según el propio autor ("Not measured on device for this size"). No disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU-Pro (correctas) | BFCL v4 total | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| fraQtl NPU Q4_0 (este repo) | 1.881.825.088 | no disponible | Q4_0 GGUF | 3.401 | 1.546 | Apache 2.0 | Hugging Face (qualcomm-ai-hub-community) |
| unsloth Q4_0 (Qwen3.5-2B-GGUF) | 1.881.825.088 (mismo base) | no disponible | Q4_0 GGUF | 3.391 | 1.532 | Apache 2.0 | Hugging Face (unsloth) |
| Qwen/Qwen3.5-2B original bf16 | 1.881.825.088 | no disponible | bf16 | 3.633 | 1.577 | Apache 2.0 | Hugging Face (Qwen) |

Las tres variantes comparten el mismo modelo base y por tanto el mismo tamaño y licencia; la comparación relevante es la fidelidad al original tras la cuantización, donde el fichero fraQtl reduce las respuestas alteradas y las respuestas correctas rotas frente a unsloth Q4_0, y mejora la KL en tarea y general. No se dispone de comparaciones con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha publicado un build del fichero y las métricas provienen de una única ejecución; no hay mediciones en dispositivo para este tamaño.
- El modelo es únicamente de texto; no se documentan capacidades de visión ni audio.
- Los idiomas soportados no están declarados en la información disponible; no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- La longitud de contexto no está especificada; debe consultarse en la model card de Qwen/Qwen3.5-2B antes de usarlo en producción con ventanas largas.
- Riesgo de alucinación inherente a un modelo de 2B: en MMLU-Pro el original bf16 acierta 3.633 de 12.032 preguntas (aproximadamente 30 %), por lo que la cuantización no corrige la precisión limitada del base.
- La cuantización Q4_0 altera respuestas incluso respecto al original: 3.663 respuestas cambiadas y 752 respuestas correctas rotas en MMLU-Pro. En tool calling, el límite inferior de confianza para rechazos queda a 0,4 filas del umbral fijado por el autor, por lo que la paridad con unsloth Q4_0 en esa dimensión no está garantizada estadísticamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen3.5-2B y las condiciones del repositorio comunitario de Qualcomm antes de redistribuir.
- El soporte NPU depende del backend Hexagon de llama.cpp y de un SoC Snapdragon compatible; fuera de ese hardware se ejecuta en CPU/GPU con el rendimiento habitual de llama.cpp.
- El repositorio tiene 518 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.5-2B-NPU-fraQtl
- Repositorio canónico del contribuidor: https://huggingface.co/fraQtl/Qwen3.5-2B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Comparador Q4_0 de unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Paper de referencia del método de redondeo (GPTQ, Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- llama.cpp (formato GGUF y backend Hexagon): https://github.com/ggml-org/llama.cpp
