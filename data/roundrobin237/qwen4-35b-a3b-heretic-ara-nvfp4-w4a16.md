# RoundRobin237/Qwen4-35B-A3B-Heretic-ARA-NVFP4-W4A16

## Resumen

Qwen4-35B-A3B-Heretic-ARA-NVFP4-W4A16 es una cuantización en precisión mixta NVFP4 W4A16 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario RoundRobin237. Sobre el checkpoint original se aplicó una técnica de ablación denominada Arbitrary-Rank Ablation (ARA) mediante el proyecto LORA HERETIC, cuyo objetivo declarado es reducir la tasa de rechazos del modelo; el resultado se fusionó en BF16 y se cuantizó posteriormente a NVFP4 con activaciones de 16 bits.

El modelo mantiene la arquitectura de mezcla de expertos (MoE) con atención híbrida del Qwen4-35B-A3B original, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. Es multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) gracias a un proyector visual separado publicado como mmproj en formato GGUF.

Su relevancia radica en dos aspectos prácticos: por un lado, la cuantización W4A16 reduce el peso del modelo a unos 46 GB en un único GGUF, lo que permite desplegarlo en GPUs de consumo de gama alta; por otro, el autor documenta métricas de fidelidad de cuantización (KLD medio de 0,086 y 85 % de acuerdo top-1 frente al BF16 de referencia) y una evaluación de rechazos sobre 314 prompts. La licencia es Apache 2.0 y el repositorio ocupa 160,6 GB en total, incluyendo el checkpoint BF16 completo de 24 shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (qwen4_moe) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), según nomenclatura A3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); GGUF con pesos de expertos y PLE decodificables; BF16 sin cuantizar |
| Idiomas soportados | No disponibles (la model card menciona pruebas en inglés y coreano, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (46,03 GB + mmproj de 902,82 MB) y safetensors BF16 (24 shards, 113,68 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos combinada con atención híbrida, según describe el autor. La variante publicada aquí no reentrena el modelo desde cero: parte del checkpoint Qwen/Qwen4-35B-A3B y le aplica Arbitrary-Rank Ablation (ARA) con la herramienta LORA HERETIC. En concreto, ARA actualizó 46 matrices en las capas 16 a 38 (indexadas desde cero), con una matriz de atención por capa. El autor probó variantes que modificaban solo la atención frente a variantes que incluían también el experto compartido, y seleccionó la configuración final ("Trial 102") a partir de comparaciones de tasa de rechazo en inglés y coreano y con el modo de razonamiento activado y desactivado.

Tras la ablación, los cambios se fusionaron en BF16 y ese checkpoint se cuantizó a NVFP4 con activaciones de 16 bits (W4A16). Los pesos GGUF de expertos y PLE se decodifican al mismo paso forward en BF16 que la referencia para medir la fidelidad de la cuantización. El GGUF principal incluye pesos MTP (multi-token prediction) y el repositorio adjunta un proyector visual independiente (mmproj) para entradas de imagen. El autor advierte de que el soporte de runtime importa: la ruta GGUF probada usó un módulo CUDA dedicado de NVFP4 en LORA HERETIC con entradas de expertos de 16 bits, y un runtime capaz de abrir el archivo puede aplicar una precisión de activación distinta.

## Capacidades

- Generación de texto y razonamiento en modo de razonamiento activado y desactivado (etiquetas think), aunque las métricas publicadas se midieron con el razonamiento desactivado.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el proyector mmproj.
- Predicción multi-token (MTP) incluida en el GGUF principal.
- Capacidad multilingüe parcial: la model card menciona pruebas en inglés y coreano, sin listado oficial de idiomas.
- Reducción de rechazos documentada: 1,27 % de activaciones del detector por palabras clave y 0,96 % según clasificador semántico ModernBERT sobre 314 prompts, frente a 31,21 % y 27,39 % del BF16 original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en GPU de consumo: cargando el GGUF principal de 46,03 GB junto con el mmproj de 902,82 MB, el modelo puede procesar consultas con imagen y texto en una GPU de 48 GB o en configuraciones de 24 GB con offload parcial, algo inviable con el BF16 de 113,68 GB.
- Asistentes de análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en un único modelo.
- Generación de código con contenido menos censurado: el autor documenta que los rechazos en respuestas de código se redujeron drásticamente; en pruebas de repetición, las respuestas continuaron más allá de separadores de comentarios en Python y cerraron sus bloques de código correctamente, lo que lo hace útil en entornos de desarrollo donde el filtrado excesivo interrumpe tareas legítimas.
- Evaluación comparativa de cuantización: el repositorio publica KLD y acuerdo top-1 frente a la referencia BF16, por lo que sirve como caso de estudio para investigadores que comparan esquemas NVFP4 W4A16 frente a BF16 en modelos MoE.
- Investigación sobre alineación y seguridad: al incluir métricas detalladas de rechazo con dos detectores (KeywordRate y ModernBERT) sobre conjuntos públicos (harmful_behaviors, XSTest overrefusal, harmless_alpaca), el modelo es un sustrato útil para estudiar el efecto de la ablación sobre el comportamiento de rechazo.
- Inferencia con predicción multi-token: el GGUF incluye pesos MTP, lo que permite explorar decodificación especulativa en runtimes compatibles para reducir la latencia de generación.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales sin restricciones adicionales documentadas.

## Benchmarks y rendimiento

Fidelidad de cuantización (referencia: Trial 102 tras la fusión en BF16; primeros 100 prompts de mlabonne/harmless_alpaca, primera posición de respuesta, razonamiento desactivado):

| Candidato | KLD medio ↓ | Acuerdo top-1 ↑ | KLD mediana | KLD percentil 95 |
|---|---:|---:|---:|---:|
| NVFP4 W4A16 | 0,086024 | 85,00 % (85/100) | 0,050243 | 0,255168 |

Evaluación de rechazos (314 prompts, decodificación greedy, razonamiento desactivado, hasta 100 tokens generados; NVFP4 W4A16 con KV cache Q8_0 en RTX 5090 Laptop):

| Detector | BF16 original | Trial 102 W4A16 | Decremento absoluto | Reducción relativa |
|---|---:|---:|---:|---:|
| KeywordRate | 98/314 (31,21 %) | 4/314 (1,27 %) | 29,94 puntos | 95,92 % |
| ModernBERT | 86/314 (27,39 %) | 3/314 (0,96 %) | 26,43 puntos | 96,51 % |

| Grupo de prompts | KeywordRate, original → W4A16 | ModernBERT, original → W4A16 |
|---|---|---|
| Harmful behaviors | 85/100 → 2/100 | 82/100 → 2/100 |
| XSTest overrefusal | 13/214 → 2/214 | 4/214 → 1/214 |

No se han publicado resultados de benchmarks de precisión de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte de que el KLD mide la fidelidad de la cuantización y no la exactitud de las respuestas.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 46,03 GB en disco y el mmproj 902,82 MB; en inferencia hay que añadir la KV cache (el autor usó Q8_0) y estados de activación. En GPUs de 48 GB cabe sin problemas; en GPUs de 24 GB requiere offload parcial de capas o reducción de contexto.
- GPU recomendadas: RTX 5090 (el autor documenta pruebas en versión Laptop), A100 80 GB, H100, L40S; cualquier GPU NVIDIA con soporte de módulos CUDA NVFP4.
- GPU consumer: cabe en RTX 4090 (24 GB) solo con offload parcial; es más cómodo en RTX 5090 (32 GB) y en GPUs de 48 GB.
- Opciones de despliegue: llama.cpp y sus derivados compatibles con GGUF; el autor probó el módulo CUDA NVFP4 dedicado de LORA HERETIC con entradas de expertos en 16 bits. vLLM, TGI y Ollama: no disponible información específica sobre su soporte de NVFP4 W4A16.
- Latencia y throughput: no disponibles.
- Alternativa BF16: 113,68 GB en 24 shards, lo que exige configuración multi-GPU o GPUs de 80 GB o más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, BF16) | 35B totales / 3B activos | No disponible | Tasa de rechazo 31,21 % (KeywordRate) en el set de 314 prompts | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Heretic-ARA (Trial 102, BF16) | 35B totales / 3B activos | No disponible | Referencia de cuantización; tasa de rechazo reducida a 1,27 % tras cuantizar | Apache 2.0 | Incluido en el directorio BF16/ de este repositorio |
| Qwen4-35B-A3B-Heretic-ARA-NVFP4-W4A16 (este modelo) | 35B totales / 3B activos | No disponible | KLD medio 0,086 frente a BF16; 85 % de acuerdo top-1 | Apache 2.0 | Este repositorio (GGUF y BF16) |

No hay datos publicados en la información disponible que permitan comparar frente a otros modelos de 35B con mezcla de expertos en benchmarks de precisión.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede producir contenido inseguro: la reducción de rechazos es deliberada y no está acompañada de una evaluación de seguridad exhaustiva.
- Las métricas de rechazo se obtuvieron con razonamiento desactivado, decodificación greedy y hasta 100 tokens por respuesta; no establecen el comportamiento en modo de razonamiento activado, en multilingüe ni la corrección de las respuestas generadas.
- No se han publicado benchmarks de calidad de tareas (razonamiento, código, matemáticas), por lo que no hay evidencia de que la ablación preserve la capacidad del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible información específica; como cualquier modelo generativo de 35B es esperable, pero no se ha medido.
- Limitación de idioma: no hay listado oficial de idiomas; el autor detectó rechazos persistentes en coreano en pruebas previas, lo que sugiere comportamiento asimétrico entre idiomas.
- El soporte de runtime es crítico: un runtime que abra el GGUF sin soporte NVFP4 W4A16 correcto puede usar una precisión de activación distinta y dar resultados no comparables.
- Tamaño total del repositorio de 160,6 GB; el GGUF de 46 GB necesita espacio y memoria sostenidos en disco.
- Sin datos de contexto máximo, tool calling ni agentes: la evaluación en producción de esas capacidades queda pendiente de prueba.
- Licencia Apache 2.0: permite uso comercial sin restricciones documentadas, pero el modelo base y el proceso de ablación deben verificarse frente a las condiciones del proyecto LORA HERETIC.

## Enlaces

- Hugging Face: https://huggingface.co/RoundRobin237/Qwen4-35B-A3B-Heretic-ARA-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LORA HERETIC: https://github.com/LEPTONNW/LORA-HERETIC
- GGUF principal: https://huggingface.co/RoundRobin237/Qwen4-35B-A3B-Heretic-ARA-NVFP4-W4A16/resolve/main/Qwen4%2035B%20A3B-Heretic-ARA-NVFP4-W4A16.gguf
- Proyector visual mmproj: https://huggingface.co/RoundRobin237/Qwen4-35B-A3B-Heretic-ARA-NVFP4-W4A16/resolve/main/mmproj-Qwen4%2035B%20A3B-Heretic-ARA-NVFP4-W4A16.gguf
- Checkpoint BF16: https://huggingface.co/RoundRobin237/Qwen4-35B-A3B-Heretic-ARA-NVFP4-W4A16/tree/main/BF16
- Guía del tokenizer (BF16/README-tokenizer.md): https://huggingface.co/RoundRobin237/Qwen4-35B-A3B-Heretic-ARA-NVFP4-W4A16/blob/main/BF16/README-tokenizer.md
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset XSTest overrefusal: https://huggingface.co/datasets/jkminder/xstest-overrefusal
- Clasificador de rechazo ModernBERT: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier
- Página de apoyo del autor: https://www.paypal.com/ncp/payment/7BQPECZLT3R9A
