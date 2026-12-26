# WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090

## Resumen

Muse-Glimmer-1.5-30B-NInfer-3090 es un artefacto de conversión en formato nativo `.ninfer` del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicado por WarlaxZ para el fork de NInfer orientado a RTX 3090 (ashalliants/ninfer-3090). El modelo original, de 30B parámetros densos y publicado el 18 de diciembre de 2026, se tomó desde el checkpoint con cuantización INT4 con conciencia de cuantización (QAT) de Meta, e incorpora el drafter DFlash2 de 5 capas para decodificación especulativa y la torre de visión de 50 capas en BF16, lo que permite entrada de texto e imagen.

La relevancia de este artefacto reside en que permite ejecutar un modelo de 30B con visión sobre una única GPU de consumo (RTX 3090, 24 GB), gracias a la codificación de los pesos INT4 de Meta en superbioques GGML Q4_K sin re-redondeo y a la decodificación especulativa con verificación en árbol, que eleva el throughput de decodificación de 49,2 tok/s (generación plana) a 162,5 tok/s en chat y 253,1 tok/s en código.

No es un checkpoint de Transformers, ni una distribución Safetensors ni un GGUF: requiere los ejecutables de ese fork con soporte de Muse Glimmer y proyecciones Q4_K para el drafter, y las builds sin ese soporte rechazan el artefacto al arrancar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`MuseGlimmerForConditionalGeneration`): texto + torre de visión + drafter DFlash2 |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 134.144 tokens en generación plana (con 1 GiB de VRAM libre); 65.536 tokens con DFlash2 |
| Tipos de cuantizacion | INT4 QAT del modelo base reencodificado a GGML Q4_K (sin re-redondeo); drafter: Q4_K en atención/MLP, Q8 en Q/K/V, Q4 en proyección de features; embeddings en BF16; torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor nativo `.ninfer` (versión 3); no es GGUF ni Safetensors |
| Pipeline (tag) | image-text-to-text |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B-INT4` |
| Ficheros | `glimmer15-vision.ninfer` (21,83 GiB, texto+imagen) y `glimmer15.ninfer` (18,25 GiB, solo texto) |
| Tamaño del repositorio | 43,0 GB |
| SHA-256 (vision) | `0f8ab7b69ca5d00c35ab3dace9a8822ed66ce3e533b814028c28451c234cbfc6` |

## Arquitectura y entrenamiento

El modelo base de Meta es un transformer denso de 30B parámetros con entrenamiento con conciencia de cuantización (QAT) en INT4. Meta almacena cada matriz de texto como códigos uint4 con una escala FP16 y un offset FP16 por cada 256 valores. El conversor reencoda cada grupo como un superbioque GGML Q4_K manteniendo los códigos intactos (cada sub-bloque con escala y mínimo 1, y `dmin` como producto FP16 de offset y escala), de modo que el artefacto conserva los pesos tal como los entrenó Meta sin re-redondear. Los embeddings de tokens se guardan en BF16 exacto. El texto se decodifica con divergencia KL de 0,0008 frente a un forward FP32 en NumPy de los pesos INT4 de Meta, con un 97,85 % de coincidencia en la opción top (1.024 tokens de prosa en inglés).

El artefacto añade dos componentes. El drafter DFlash2 de Meta, de 5 capas, cuantizado desde su fuente BF16: sus proyecciones de salida de atención y MLP son GGML Q4_K, codificadas con un port del `quantize_row_q4_K_ref` de ggml que coincide byte a byte, lo que permite ejecutarlas con el mismo kernel int8 de tensor cores que las verificaciones del modelo objetivo; la proyección de features es Q4 y las proyecciones de query/key/value son Q8. El drafter solo propone tokens y el modelo objetivo verifica cada uno, por lo que afecta a la velocidad y no al contenido generado. La torre de visión es el codificador de imagen de 50 capas de Meta, en BF16 sin cambios; el motor la mantiene en RAM y toma VRAM prestada mientras codifica una imagen.

El prefill se ejecuta en bloques de 4.096 tokens mediante cuBLAS int8, con ambas partes rotadas bloque a bloque (transformada de Hadamard), con la misma divergencia KL medida frente al modelo BF16 (0,000757). No se dispone de datos sobre la composición del dataset de entrenamiento ni sobre el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional (etiquetas de chat de Meta incluidas en el repositorio).
- Comprensión de imágenes junto a texto (pipeline image-text-to-text) mediante la torre de visión de 50 capas en BF16.
- Generación de código, con mejora notable de velocidad en salidas estructuradas y código mediante DFlash2.
- Decodificación especulativa con DFlash2: 15 borradores, adaptativo a 7, copias por n-grama y verificación en árbol (32 % de borradores aceptados, 4,16 tokens por ronda).
- Razonamiento visible opcional: el modelo tiene modo de pensamiento que puede desactivarse (las mediciones de chat se hicieron con las etiquetas think desactivadas).
- Contexto largo: hasta 134.144 tokens en modo plano y 65.536 con DFlash2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Entrada de audio: no disponible.

## Casos de uso

- Atención al cliente automatizada: gestiona conversaciones multi-turno con hasta 134.144 tokens de contexto en modo plano, lo que permite arrastrar historiales largos y documentación de producto sin truncar.
- Generación de código en producción: soporta el modo de pensamiento desactivable y alcanza 253,1 tok/s generando un parser ISO 8601 con tests (1.536 tokens), lo que lo hace viable para asistencia de código interactiva sobre una RTX 3090.
- Salidas estructuradas y extracción de datos: la decodificación especulativa gana más rendimiento cuanto más predecible es el texto, por lo que JSON, formularios o plantillas se sirven cerca de los 250 tok/s.
- Análisis de documentos con imagen: al incluir la torre de visión, puede describir capturas, diagramas o documentos escaneados enviados como imagen junto a una pregunta en texto.
- Servicio de chat con contexto largo en una sola GPU de consumo: 2,61k tok/s de prefill tanto a 4,5K como a 17K tokens permiten servir prompts largos en un único RTX 3090 con 24 GB.
- Verificación de respuestas con contexto documental extenso: si se necesita exactitud en la salida y no velocidad, el modo plano con 134.144 tokens de contexto ofrece máxima capacidad de contexto.
- Prototipado de investigación en multimodalidad sobre hardware accesible: permite evaluar un modelo de 30B con visión en formato INT4 QAT real, comparando su comportamiento con divergencia KL de 0,0008 frente a FP32.

## Benchmarks y rendimiento

Las mediciones se realizaron en una RTX 3090 (24 GB) con límite de potencia de 315 W, Linux bajo WSL, una petición, KV en BF16 y decodificación greedy, en ejecuciones sin throttling térmico.

| Metrica | Plano | DFlash2 |
|---|---:|---:|
| Chat: ocho prompts sin pensamiento, 1.024 tokens cada uno | 49,2 tok/s | 162,5 tok/s (32 % de borradores aceptados, 4,16 tokens por ronda) |
| Código: parser ISO 8601 con tests, 1.536 tokens | No disponible | 253,1 tok/s (252,5 en una segunda pasada) |
| Prefill servido a 4,5K tokens | 2,61k tok/s | 2,52k tok/s |
| Prefill servido a 17K tokens | 2,61k tok/s | 2,55k tok/s |
| Contexto máximo (con 1 GiB libre) | 134.144 tokens | 65.536 tokens |
| Divergencia KL frente a FP32 NumPy (pesos INT4 de Meta) | 0,0008 | No aplica |

La verificación en árbol de DFlash2 fue un 12-16 % más rápida que la verificación en cadena en esos prompts. Las cifras de DFlash2 requieren una build del motor de 2026-12-21 o posterior; el artefacto no cambia. Con `NINFER_PREFILL_CHUNK=1024` el prefill baja a 1,97k tok/s. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- GPU mínima: una RTX 3090 de 24 GB, única configuración medida y objetivo del fork ashalliants/ninfer-3090.
- VRAM: el artefacto de visión ocupa 21,83 GiB en disco; en ejecución con contexto máximo se dejan 1 GiB libres de la tarjeta. La torre de visión se mantiene en RAM y toma VRAM prestada temporalmente durante la codificación de imagen.
- Fichero solo texto: `glimmer15.ninfer` de 18,25 GiB, con los mismos pesos de texto y drafter byte a byte.
- GPU recomendadas: RTX 3090 (24 GB) es la plataforma probada; no hay datos de otras GPU en la información disponible. No cabe holgadamente en GPUs de menos de 24 GB en los tamaños publicados.
- Despliegue: motor NInfer del fork ashalliants/ninfer-3090, v0.28.1 o posterior para imágenes (v0.28.0 sirve el artefacto solo como texto). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 162,5 tok/s en chat y 253,1 tok/s en código con DFlash2; 49,2 tok/s en modo plano; prefill de 2,52k a 2,61k tok/s según modo y longitud del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NInfer-3090 (este) | 30B (INT4 Q4_K) | 134.144 tokens plano / 65.536 con DFlash2 | 162,5 tok/s chat y 253,1 tok/s código en RTX 3090 | Apache 2.0 | artefacto `.ninfer` para fork de NInfer |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B | No disponible | No disponible | No disponible en esta ficha | checkpoint de Meta |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B (INT4 QAT) | No disponible | No disponible | No disponible en esta ficha | checkpoint INT4 de Meta |
| Otros modelos de 30B con visión en RTX 3090 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos base de Meta ni de comparaciones con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de Transformers, ni Safetensors ni GGUF: solo funciona con los ejecutables del fork ashalliants/ninfer-3090 con soporte de Muse Glimmer y proyecciones Q4_K del drafter. Otras builds rechazan el artefacto al arrancar.
- Las builds anteriores a 2026-12-21 no alcanzan las cifras de DFlash2 publicadas; las anteriores a v0.28.1 sirven el artefacto de visión solo como texto.
- Con DFlash2 el contexto máximo baja de 134.144 a 65.536 tokens; para contextos mayores hay que usar el modo plano, con menor throughput.
- La velocidad de DFlash2 depende de la previsibilidad del texto: código y respuestas estructuradas ganan más, la prosa abierta gana menos.
- El drafter solo propone tokens y el modelo objetivo los verifica, por lo que no altera el contenido generado, pero introduce latencia variable según la tasa de aceptación (32 % medido en chat).
- Los pesos de texto son INT4 QAT: la precisión está limitada por la cuantización de 4 bits, con divergencia KL de 0,0008 frente a FP32 en la prueba de 1.024 tokens.
- Idiomas soportados no disponibles: no hay garantía documentada de cobertura multilingüe.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones del fork del motor NInfer y del modelo base de Meta deben verificarse en sus respectivos repositorios.
- Las mediciones se hicieron en una única petición bajo WSL; no hay datos de carga concurrente ni de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint INT4 QAT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor y conversor: https://github.com/ashalliants/ninfer-3090
- Informe de conversión: https://huggingface.co/WarlaxZ/Muse-Glimmer-1.5-30B-NInfer-3090/blob/4100f4710509a898dd6334d93e4192b214dd37da/glimmer15.ninfer.conversion.json
